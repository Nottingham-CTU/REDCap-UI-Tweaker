<?php

namespace Nottingham\REDCapUITweaker;


// Exit if not in project context.
if ( !isset( $_GET['pid'] ) )
{
	exit;
}


// If alternate record status dashboard is disabled, redirect to the regular one.
if ( ! $module->getProjectSetting('alt-rsd') )
{
	header( 'Location: ' . APP_PATH_WEBROOT_FULL . 'redcap_v' . REDCAP_VERSION .
	        '/DataEntry/record_status_dashboard.php?pid=' . intval( $_GET['pid'] ) );
	exit;
}



// If the Custom Record Naming module is enabled, identify the arm IDs which should be hidden or
// for which new records cannot be created.
$listArmsHide = [];
$listArmsProhibitNew = [];
if ( $module->isModuleEnabled( 'custom_record_naming', $module->getProjectId() ) )
{
	$crnModule = \ExternalModules\ExternalModules::getModuleInstance( 'custom_record_naming' );
	$listCRNArms = $crnModule->getProjectSetting( 'scheme-arm' );
	if ( is_array( $listCRNArms ) )
	{
		$listCRNAllowNew = $crnModule->getProjectSetting( 'scheme-allow-new' );
		$listCRNAllowNewLogic = $crnModule->getProjectSetting( 'scheme-allow-new-logic' );
		$listCRNAllowAccessLogic = $crnModule->getProjectSetting( 'scheme-allow-access-logic' );
		if ( is_array( $listCRNAllowNew ) )
		{
			foreach ( $listCRNAllowNew as $i => $itemCRN )
			{
				if ( $itemCRN == 'S' ) // Only permit new record via public survey.
				{
					$listArmsProhibitNew[] = $listCRNArms[ $i ];
				}
			}
		}
		if ( is_array( $listCRNAllowNewLogic ) )
		{
			foreach ( $listCRNAllowNewLogic as $i => $itemCRN )
			{
				if ( ! in_array( $listCRNArms[ $i ], $listArmsProhibitNew ) &&
				     ! $crnModule->evaluateLogic( $itemCRN, $listCRNArms[ $i ] ) )
				{
					$listArmsProhibitNew[] = $listCRNArms[ $i ];
				}
			}
		}
		if ( is_array( $listCRNAllowAccessLogic ) )
		{
			foreach ( $listCRNAllowAccessLogic as $i => $itemCRN )
			{
				if ( ! $crnModule->evaluateLogic( $itemCRN, $listCRNArms[ $i ] ) )
				{
					$listArmsHide[] = $listCRNArms[ $i ];
				}
			}
		}
	}
}



// Load the Custom Record Dashboards.
$defaultDashboard = 0;
$listDashboards = [ 0 => [ 'title' => str_replace( ['[',']'], '',
                                                   $GLOBALS['lang']['data_entry_333'] ),
                           'description' => null, 'filter_logic' => null, 'orientation' => 'H',
                           'group_by' => 'event', 'selected_forms_events' => null, 'arm' => null,
                           'sort_event_id' => null,
                           'sort_field_name' => null, 'sort_order' => null ] ];
$queryDashboards = $module->query( 'SELECT * FROM redcap_record_dashboards WHERE project_id = ? ' .
                                   'ORDER BY title', [ $module->getProjectId() ] );
while ( $infoDashboard = $queryDashboards->fetch_assoc() )
{
	$dashboardID = intval( $infoDashboard['rd_id'] );
	unset( $infoDashboard['rd_id'], $infoDashboard['project_id'] );
	if ( strpos( $infoDashboard['description'], '@DEFAULT' ) )
	{
		$infoDashboard['description'] =
			str_replace( '@DEFAULT', '', $infoDashboard['description'] );
		if ( $defaultDashboard == 0 )
		{
			$defaultDashboard = $dashboardID;
			unset( $listDashboards[0] );
			$listDashboards = [ $dashboardID => $infoDashboard ] + $listDashboards;
			continue;
		}
	}
	$listDashboards[ $dashboardID ] = $infoDashboard;
}

$selectedDashboard = intval( $_GET['rsd'] ?? $defaultDashboard );
if ( ! isset( $listDashboards[ $selectedDashboard ] ) )
{
	$selectedDashboard = $defaultDashboard;
}



// Identify arm (which may be selected by dashboard or user).
$queryArms = $module->query( 'SELECT * FROM redcap_events_arms WHERE project_id = ? ' .
                             'ORDER BY arm_num', [ $module->getProjectId() ] );
$listArms = [];
while ( $infoArm = $queryArms->fetch_assoc() )
{
	if ( in_array( $infoArm['arm_id'], $listArmsHide ) )
	{
		continue;
	}
	unset( $infoArm['project_id'] );
	$listArms[] = $infoArm;
}

foreach ( $listDashboards as $dashboardID => $infoDashboard )
{
	if ( $infoDashboard['arm'] !== null &&
	     ! in_array( $infoDashboard['arm'], array_column( $listArms, 'arm_num' ) ) )
	{
		unset( $listDashboards[ $dashboardID ] );
		if ( $dashboardID == $selectedDashboard )
		{
			$selectedDashboard = $defaultDashboard;
			if ( ! isset( $listDashboards[ $selectedDashboard ] ) )
			{
				$selectedDashboard = array_key_first( $listDashboards );
			}
		}
	}
}

$selectedArm = $listDashboards[ $selectedDashboard ]['arm'];
if ( $selectedArm === null )
{
	$selectedArm = intval( $_GET['arm'] ?? -1 );
	if ( ! in_array( $selectedArm, array_column( $listArms, 'arm_num' ) ) )
	{
		$selectedArm = intval( array_column( $listArms, 'arm_num' )[0] );
	}
}



// Get the columns to display.
$listColumns = [];
$infoRecIDField = $module->query( 'SELECT field_name, element_label FROM redcap_metadata WHERE ' .
                                  'project_id = ? ORDER BY field_order LIMIT 1',
                                  [ $module->getProjectId() ] )->fetch_assoc();
$listColumns[] = [ 'type' => 'text', 'header' => $infoRecIDField['element_label'],
                   'data' => '[record-name]',
                   'link' => "concat([redcap-version-url],'DataEntry/record_home.php?pid='," .
                             "[project-id],'&arm=',[arm-number],'&id=',[record-name])" ];
$listUserForms = array_column( array_map( fn( $i ) => explode( ',', $i ),
                                          explode( '][', substr( $module->getUser()
                                                           ->getRights()['data_entry'], 1, -1 ) ) ),
                               1, 0 );
$queryForms = $module->query( 'SELECT em.event_id, em.descrip, ef.form_name FROM ' .
                              'redcap_events_metadata em JOIN redcap_events_forms ef ON ' .
                              'em.event_id = ef.event_id JOIN redcap_metadata m ON ef.form_name =' .
                              ' m.form_name AND m.form_menu_description IS NOT NULL WHERE ' .
                              'em.arm_id = ? AND m.project_id = ? ORDER BY em.day_offset, ' .
                              'm.field_order',
                              [ array_column( $listArms, 'arm_id', 'arm_num' )[ $selectedArm ],
                                $module->getProjectId() ] );
$prevEventID = null;
while ( $infoForm = $queryForms->fetch_assoc() )
{
	if ( in_array( $listUserForms[ $infoForm['form_name'] ], [ '0', '128' ] ) )
	{
		continue;
	}
	if ( $prevEventID === null )
	{
		$listColumns[0]['event'] = $infoForm['event_id'];
	}
	$listColumns[] = [ 'type' => 'status', 'header' => $infoForm['descrip'],
	                   'data' => $infoForm['form_name'], 'event' => $infoForm['event_id'],
	                   'merge' => $prevEventID == $infoForm['event_id'] ];
	$prevEventID = $infoForm['event_id'];
}


// Get the records for the selected dashboard/arm.
$userDAG = $module->getUser()->getRights()['group_id'];
$queryRecords = $module->query( 'SELECT record FROM redcap_record_list WHERE project_id = ? ' .
                                'AND arm = ? ' . ( $userDAG == '' ? '' : 'AND dag_id = ? ' ) .
                                'ORDER BY sort, record',
                                [ $module->getProjectId(), $selectedArm ] +
                                ( $userDAG == '' ? [] : [ 2 => $userDAG ] ) );
$listRecords = [];
while ( $infoRecord = $queryRecords->fetch_assoc() ) $listRecords[] = $infoRecord['record'];
$numRecords = count( $listRecords );
$recordSlice = 25;



// If an ajax POST request get the rows for the records.
if ( isset( $_POST['recordrow'] ) )
{
	$even = false;
	$listFormLabels = \REDCap::getInstrumentNames();
	$recordIndex = 0;
	while ( $recordIndex < $numRecords && $listRecords[ $recordIndex ] != $_POST['recordrow'] )
	{
		$recordIndex++;
	}
	for ( $i = 0; $i < $recordSlice && $recordIndex + $i < $numRecords; $i++ )
	{
		$recordID = $listRecords[ $recordIndex + $i ];
		echo '<tr>';
		$firstCol = true;
		$finishCol = false;
		foreach ( $listColumns as $infoColumn )
		{
			$finishCol = $finishCol && ! ( $infoColumn['merge'] ?? false );
			if ( $finishCol )
			{
				echo "</span></td>";
			}
			if ( $finishCol || $firstCol )
			{
				echo '  <td><span>';
			}
			if ( $infoColumn['type'] == 'text' )
			{
				if ( $infoColumn['link'] ?? '' != '' )
				{
					echo '<a href="',
					     $module->escape(
							\REDCap::evaluateLogic( $infoColumn['link'], $module->getProjectId(),
							                        $recordID, $infoColumn['event'] ?? null,
							                        1, '', '', null, true ) ),
					     '" style="text-decoration:underline;grid-row-end:span 2">';
				}
				else
				{
					echo '<span style="grid-row-end:span 2">';
				}
				echo $module->escape(
						\REDCap::evaluateLogic( $infoColumn['data'], $module->getProjectId(),
						                        $recordID, $infoColumn['event'] ?? null,
						                        1, '', '', null, true ) );
				echo ( $infoColumn['link'] ?? '' != '' ) ? '</a>' : '</span>';
			}
			elseif ( $infoColumn['type'] == 'status' )
			{
				$formStatus = $module->query( "SELECT concat(ifnull(group_concat(DISTINCT `value`" .
				                              "),'-'),if(count(*)<2,'','+')) val FROM " .
				                              \REDCap::getDataTable($module->getProjectId()) .
				                              " WHERE project_id = ? AND field_name = ? AND " .
				                              "event_id = ? AND record = ?",
				                              [ $module->getProjectId(),
				                                $infoColumn['data'] . '_complete',
				                                $infoColumn['event'],
				                                $recordID ] )->fetch_assoc()['val'];
				$formStatusText = '';
				$formStatusText = ( strpos( $formStatus, '0' ) === false
				                    ? $formStatusText : '&#10;' . $GLOBALS['lang']['global_92'] );
				$formStatusText = ( strpos( $formStatus, '1' ) === false
				                    ? $formStatusText : '&#10;' . $GLOBALS['lang']['global_93'] );
				$formStatusText = ( strpos( $formStatus, '2' ) === false
				                    ? $formStatusText : '&#10;' . $GLOBALS['lang']['survey_28'] );
				$formHasQuery = $module->query( 'SELECT 1 FROM redcap_data_quality_status WHERE ' .
				                                'project_id = ? AND record = ? AND event_id = ? ' .
				                                'AND field_name IN( SELECT field_name FROM ' .
				                                'redcap_metadata WHERE project_id = ? AND ' .
				                                'form_name = ? ) AND query_status = ? LIMIT 1',
				                                [ $module->getProjectId(), $recordID,
				                                  $infoColumn['event'], $module->getProjectId(),
				                                  $infoColumn['data'], 'OPEN' ] )->fetch_assoc();
				$formIsLocked = in_array( $formStatus, ['0', '1', '2'] ) &&
				                $module->query( 'SELECT 1 FROM redcap_locking_data WHERE ' .
				                                'project_id = ? AND record = ? AND event_id = ? ' .
				                                'AND form_name = ?',
				                                [ $module->getProjectId(), $recordID,
				                                  $infoColumn['event'], $infoColumn['data'] ] )
				                               ->fetch_assoc();
				$formStatusIcon = '';
				$formStatusIcon = ( $formStatus == '-' )
				                  ? $module->getIconUrl('gray') : $formStatusIcon;
				$formStatusIcon = ( $formStatus == '0' )
				                  ? $module->getIconUrl('red') : $formStatusIcon;
				$formStatusIcon = ( $formStatus == '1' )
				                  ? $module->getIconUrl('yellow') : $formStatusIcon;
				$formStatusIcon = ( $formStatus == '2' )
				                  ? APP_PATH_IMAGES . 'circle_green.png' : $formStatusIcon;
				$formStatusIcon = ( $formStatus == '0+' )
				                  ? $module->getIconUrl('reds') : $formStatusIcon;
				$formStatusIcon = ( $formStatus == '1+' )
				                  ? $module->getIconUrl('yellows') : $formStatusIcon;
				$formStatusIcon = ( $formStatus == '2+' )
				                  ? APP_PATH_IMAGES . 'circle_green_stack.png' : $formStatusIcon;
				$formStatusIcon = ( $formStatusIcon == '' )
				                  ? $module->getIconUrl('blues') : $formStatusIcon;
				echo '<a href="',
				     $module->escape(
				        \REDCap::evaluateLogic( '[form-url:' . $infoColumn['data'] . ']',
				                                $module->getProjectId(), $recordID,
				                                $infoColumn['event'] ?? null,
				                                1, '', '', null, true ) ),
				     '" style="grid-row-end:span 2" title="', $module->escape( $recordID ), '&#10;',
				     ( \REDCap::isLongitudinal() ?
				       ( $module->escape( $infoColumn['header'] ) . '&#10;' ) : '' ),
				     $module->escape( $listFormLabels[ $infoColumn['data'] ] ), $formStatusText,
				     '"><img src="', $formStatusIcon, '"></a>';
				echo '<span>';
				if ( $formHasQuery )
				{
					echo '<i class="far fa-message"></i>';
				}
				echo '</span><span>';
				if ( $formIsLocked )
				{
					echo '<i class="fas fa-lock"></i>';
				}
				echo '</span>';
			}
			$firstCol = false;
			$finishCol = true;
		}
		echo '</tr>';
	}
	exit;
}

foreach ( $listRecords as $i => $recordID )
{
	if ( $i % $recordSlice != 0 )
	{
		unset( $listRecords[ $i ] );
	}
}
$jsonRecords = $module->escapeJSString( json_encode( array_values( $listRecords ) ) );


// Display the project header
require_once APP_PATH_DOCROOT . 'ProjectGeneral/header.php';

?>

<div class="projhdr"><i class="fas fa-th"></i> <?php echo $GLOBALS['lang']['global_91']; ?></div>

<?php
if ( count( $listDashboards ) > 1 )
{
?>
<div id="sub-nav" style="width:calc(100% - 10px)">
 <ul>
<?php
	foreach ( $listDashboards as $dashboardID => $infoDashboard )
	{
		$linkURL = $_SERVER['REQUEST_URI'];
		$linkURL = preg_replace( '/((?)|&)rsd=[^&]*/', '$2', $linkURL ) . '&rsd=' . $dashboardID;
		echo '  <li', ( $dashboardID == $selectedDashboard ? ' class="active"' : '' ),'><a href="',
		     $linkURL, '">', $module->escape( $infoDashboard['title'] ), "</a></li>\n";
	}
?>
 </ul>
</div>
<?php
}
$infoDashboard = $listDashboards[ $selectedDashboard ];
?>

<div style="float:right;margin:0 10px 20px 20px;background-color:#eee;border:solid 1px #ccc">
 <table style="margin:4px">
  <tbody>
   <tr><th colspan="2"><?php echo $GLOBALS['lang']['data_entry_178']; ?></th></tr>
   <tr>
    <td>
     <img src="<?php echo $module->getIconUrl('red'); ?>">
     <?php echo $GLOBALS['lang']['global_92'], "\n"; ?>
    </td>
    <td>
     <img src="<?php echo $module->getIconUrl('gray'); ?>">
     <?php echo $GLOBALS['lang']['global_92'], ' ', $GLOBALS['lang']['data_entry_205'], "\n"; ?>
    </td>
   </tr>
   <tr>
    <td>
     <img src="<?php echo $module->getIconUrl('yellow'); ?>">
     <?php echo $GLOBALS['lang']['global_93'], "\n"; ?>
    </td>
    <td></td>
   </tr>
   <tr>
    <td>
     <img src="<?php echo APP_PATH_IMAGES, 'circle_green.png'; ?>">
     <?php echo $GLOBALS['lang']['survey_28'], "\n"; ?>
    </td>
    <td></td>
   </tr>
   <tr>
    <td style="padding-right:8px">
     <img src="<?php echo $module->getIconUrl('blues'); ?>">
     <?php echo $GLOBALS['lang']['data_entry_281'], "\n"; ?>
    </td>
    <td>
     <img src="<?php echo APP_PATH_IMAGES, 'circle_green_stack.png'; ?>">
     <img src="<?php echo $module->getIconUrl('yellows'); ?>">
     <img src="<?php echo $module->getIconUrl('reds'); ?>">
     <?php echo $GLOBALS['lang']['data_entry_282'], "\n"; ?>
    </td>
   </tr>
  </tbody>
 </table>
</div>
<div style="margin-right:10px">
<?php
$dashboardDescription = $GLOBALS['lang']['data_entry_176'];
if ( $selectedDashboard != 0 )
{
	$infoDashboard['description'] = htmlspecialchars( $infoDashboard['description'], ENT_QUOTES );
	while ( $infoDashboard['description'] != $dashboardDescription )
	{
		$dashboardDescription = $infoDashboard['description'];
		$infoDashboard['description'] =
			preg_replace_callback( '/&lt;((?<t1>a) href=&quot;((?(?=&quot;)|.)*)&quot;( target=' .
                              '&quot;_blank&quot;)?|(?<t2>b|i|u|sub|sup))&gt;(.*?)&lt;\/' .
                              '((?P=t1)|(?P=t2))&gt;/',
                              function( $m )
                              {
                                return '<' . $m[2] . $m[5] .
                                       ( $m[2] == '' ? '' : ( ' href="' . $m[3] . '"' .
                                         ( $m[4] == '' ? '' : ' target="_blank"' ) ) ) .
                                       '>' . $m[6] . '</' . $m[7] . '>';
                              },
                              $infoDashboard['description'] );
	}
	$dashboardDescription =
		\Piping::replaceVariablesInLabel( trim( nl2br( $dashboardDescription ) ),
		                                  decodeLabel: false );
}
echo $dashboardDescription;
?>
</div>
<div style="clear:both"></div>

<?php
if ( $infoDashboard['arm'] == null )
{
?>
<div class="extra-nav" style="width:calc(100% - 10px);margin:15px 0">
 <ul>
<?php
	foreach ( $listArms as $infoArm )
	{
		$linkURL = $_SERVER['REQUEST_URI'];
		$linkURL = preg_replace( '/((?)|&)arm=[^&]*/', '$2', $linkURL ) .
		           '&arm=' . $infoArm['arm_num'];
		echo '  <li', ( $infoArm['arm_num'] == $selectedArm ? ' class="active"' : '' ),
		     ' style="float:left"><a href="', $linkURL, '">',
		     $module->escape( $infoArm['arm_name'] ), "</a></li>\n";
	}
?>
 </ul>
</div>
<?php
}
?>

<div style="display:flex;margin:15px 30px 15px 0;clear:both">
 <span style="white-space:nowrap"><?php echo $numRecords, ' ',
                                             $GLOBALS['lang']['data_entry_173']; ?></span>
 <progress style="margin-left:30px;width:100%" id="rsd_progress"
           value="0" max="<?php echo count( $listRecords ); ?>"></progress>
</div>

<table class="dataTable" id="ptdashboard">
 <thead>
  <tr>
<?php
$firstCol = true;
$finishCol = false;
foreach ( $listColumns as $infoColumn )
{
	$finishCol = $finishCol && ! ( $infoColumn['merge'] ?? false );
	if ( $finishCol )
	{
		echo "</th>\n";
	}
	if ( $finishCol || $firstCol )
	{
		echo '   <th>';
	}
	if ( ! ( $infoColumn['merge'] ?? false ) )
	{
		echo $module->escape( $infoColumn['header'] );
	}
	$firstCol = false;
	$finishCol = true;
}
?>
  </tr>
 </thead>
 <tbody>
 </tbody>
</table>

<script type="text/javascript">
 $('head').append('<style type="text/css">#ptdashboard{border-top:solid 1px #ccc;border-left:' +
                  'solid 1px #ccc;border-collapse:separate;border-spacing:0} #ptdashboard thead ' +
                  'th:first-child{z-index:99} #ptdashboard thead th{position:sticky !important;' +
                  'top:var(--page-top,0px);background-color:#ffffe0;z-index:98} #ptdashboard ' +
                  'th:first-child, #ptdashboard td:first-child{position:sticky;left:0px;' +
                  'z-index:97} #ptdashboard th, #ptdashboard td{border-right:solid 1px #ccc;' +
                  'border-bottom:solid 1px #ccc;padding:4px} #ptdashboard tbody tr:hover ' +
                  'td{background-color:#e6f0ff !important} #ptdashboard tbody td > span ' +
                  '{display:grid;grid-template-rows:1fr 1fr;grid-auto-flow:column} #ptdashboard ' +
                  'tbody td > span > span {font-size:8px;width:12px;margin:-1px 0 0 -3px}</style>')
 $(function ()
 {
   var vListRecords = JSON.parse(<?php echo $jsonRecords; ?>)
   var vFnRetrieve = function ( i )
   {
     $.post( '', { 'recordrow' : vListRecords[i] },
             function( vResult )
             {
               $('#ptdashboard tbody').append( vResult )
               while ( $('#ptdashboard tbody tr:not(.odd):not(.even):first').length > 0 )
               {
                 var vRow = $('#ptdashboard tbody tr:not(.odd):not(.even):first')
                 vRow.addClass( ( vRow.prev().length == 0 || vRow.prev().hasClass('even') )
                                ? 'odd' : 'even' )
               }
               $('#rsd_progress').val( i + 1 )
               if ( i + 1 < vListRecords.length )
               {
                 vFnRetrieve( i + 1 )
               }
               else
               {
                 setTimeout( ()=>$('#rsd_progress').css('opacity','0'), 800 )
               }
             } )
   }
   if ( vListRecords.length > 0 )
   {
     vFnRetrieve( 0 )
   }
   else
   {
     $('#rsd_progress').css('opacity','0')
   }
 })
</script>

<?php

// Display the project footer
require_once APP_PATH_DOCROOT . 'ProjectGeneral/footer.php';
