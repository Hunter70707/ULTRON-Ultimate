#!/usr/bin/env python3
"""ULTRON Ultimate - 338 screen inventory generator. Source: user master prompt Part 6."""
import json, pathlib
ROOT = pathlib.Path(__file__).parent
G = [
 ("A","Main Interfaces","Welcome and onboarding|Home Dashboard|AI Chat|Voice Assistant|Supreme Command Center|Mission Control|Floating Assistant|Global Command Palette|Universal Search"),
 ("B","Supreme Intelligence","Supreme Intelligence Overview|Intelligence Decision Center|Intent and Context Inspector|Strategic Planning|Task Decomposition|Model Reasoning Monitor|Confidence and Uncertainty Inspector|Verification Center|Intelligence Routing|Self-Improvement and Feedback|Intelligence History"),
 ("C","Universal Agent Ecosystem","Agent Dashboard|Agent Creator|Agent Factory|Agent Template Library|Agent Details|Agent Instructions Editor|Agent Capabilities|Agent Permissions|Agent Memory|Agent Testing Lab|Agent Evaluation|Agent Version History|Agent Cloning|Agent Teams|Team Details|Team Communication|Agent Council|Agent Debate|Agent-to-Agent Activity|Agent Universe Map|Agent Marketplace|Built-in Agents|Custom Agents|Private Agents|Team Agents|Community Agents|Imported Agents|Experimental Agents|Agent Security Inspection|Agent Performance Center|Agent Scheduler|Agent Activity History"),
 ("D","Model Intelligence","Model Center|Free Model Directory|Connected Providers|Provider Details|Model Comparison|Model Testing Playground|Model Routing Rules|Capability Registry|Provider Health|Free Quota Monitor|Model Usage History|Free-Only Policy Center"),
 ("E","Digital Twin","Digital Twin Overview|Personal Profile|Personal Goals|Preferences|Personal Knowledge|Twin Memory|Routines|Twin Tasks|Decision Support|Twin Permissions|Twin Activity|Twin Privacy"),
 ("F","Knowledge and Research","Knowledge Brain|Knowledge Graph|Document Library|Knowledge Collections|Semantic Search|Source Manager|Research Studio|Research Workspace|Research Sources|Evidence Inspector|Fact Verification|Source Comparison|Research Timeline|Research Report Builder|Research History|Literature and Document Review"),
 ("G","Computer Intelligence","Computer Control Overview|Live Desktop Monitor|Screen Understanding|Application Control|Mouse and Keyboard Control|Window Manager|File Operations|Terminal Control|Windows System Operations|Action Timeline|Action Replay|Permission Checkpoint|Emergency Stop"),
 ("H","Browser and Files","ULTRON Browser|Browser AI Side Panel|Tab Manager|Browser Profiles|Browser History|Bookmarks|Downloads|Website Permissions|File Manager|File Explorer|File Preview|Document Intelligence|Duplicate Detection|File Organization|Backup and Restore Files"),
 ("I","Developer Studio","Developer Dashboard|Project Explorer|Code Editor|AI Coding Assistant|Terminal|Git Center|Branch Manager|Code Review|Debugging Center|Testing Center|Dependency Manager|API Development|Database Workspace|Build Center|EXE Packaging|Documentation Generator|Developer Settings"),
 ("J","Automation and Missions","Workflow Dashboard|Workflow Builder|Workflow Node Library|Node Configuration|Workflow Debugger|Workflow Simulator|Automation Center|Active Automations|Scheduled Automations|Failed Automations|Automation Templates|Execution History|Mission Planner|Project Autopilot|Mission Roadmap|Mission Checkpoints|Mission Approval Center|Mission Recovery"),
 ("K","Integrations","Integration Hub|AI Provider Integrations|Search and Research Integrations|Developer Integrations|Productivity Integrations|Communication Integrations|Storage Integrations|Automation Integrations|Analytics Integrations|Infrastructure Integrations|Integration Details|Connection Setup|Permission Configuration|Connector Health|Integration History"),
 ("L","Productivity and Business","Projects & Tasks|Project Details|Kanban Board|Task List|Calendar|Notes|Documents|Communication Hub|Email Drafting|Meeting Assistant|Learning Academy|Learning Dashboard|AI Tutor|Quiz and Practice|Creative Studio|Image Studio|Video Studio|Audio Studio|Presentation Studio|Thumbnail Studio|Content Studio|Content Calendar|SEO Workspace|Social Media Manager|Business Intelligence|Competitor Analysis|Market Research|Sales and Marketing Intelligence|Data Intelligence|Spreadsheet Analysis|SQL Workspace|Data Visualization|Analytics Reports"),
 ("M","Memory and Management","Memory Center|Personal Memory|Project Memory|Agent Memory|Shared Memory|Memory Search|Memory Sources|Memory History|Task History|Task Details|Execution Evidence|Notifications|Approval Inbox|Analytics Center|Agent Analytics|Workflow Analytics|Project Analytics|Team Workspace|Team Members|Roles and Permissions|Shared Projects|Collaboration Activity"),
 ("N","Security and Guardian","Security Center|Security Overview|Identity and Authentication|Device Management|Session Management|Access Permissions|Agent Security|Browser Security|API Security|Data Protection|Audit Logs|Threat Detection|Incident Investigation|Guardian Intelligence|Risk Assessment|Prompt Injection Detection|Suspicious Activity|Emergency Lockdown|Security Recovery"),
 ("O","System and Reliability","System Intelligence|CPU Monitor|RAM Monitor|GPU Monitor|Storage Monitor|Network Monitor|Battery Monitor|Process Manager|Startup Manager|Diagnostics Center|Desktop Bridge Health|Cloud Health|Provider Health|Error Reports|Simulation Lab|Shadow Execution|Sandbox Management|Backup Center|Recovery Center|Restore Points|Application Update Center|Release Notes"),
 ("P","Settings","General Settings|Appearance|Themes|Colors and Accents|Typography|Interface Density|Animation and Effects|Dashboard Customization|Sidebar Customization|Voice Settings|Microphone and Audio|Wake Word|AI Settings|Model Routing|Free-Only Policy|Agent Settings|Agent Autonomy|Agent Resource Limits|Agent Memory|Computer Control|Windows Bridge|Browser Settings|Memory Settings|Privacy Settings|Security Settings|Credential Vault|Integrations Settings|Notifications|Quiet Hours|Performance|Low-Resource Mode|Network and Cloud|Account|Multi-user Management|Workspace Settings|Backup Preferences|Recovery Preferences|Developer Settings|API and SDK Settings|Experimental Features|Updates|About ULTRON"),
 ("Q","Authentication and Dialogs","Welcome Screen|Sign In|Sign Up|Account Recovery|MFA Verification|Windows Hello|Device Pairing|User Selection|Workspace Selection|Session Verification|Permission Request|High-Risk Approval|File Deletion Confirmation|Software Installation Approval|Administrator Command Approval|External Message Approval|Private Data Upload Approval|Agent Installation Inspection|Provider Connection|Integration Authorization|Import Configuration|Export Data|Emergency Lockdown Confirmation|Error Dialog|Warning Dialog|Success Dialog|Connection Failure|Quota Exhausted|Cloud Unavailable|Recovery Confirmation"),
]
BATCH = {"A":2,"B":2,"C":3,"D":4,"E":4,"F":5,"G":5,"H":6,"I":6,"J":7,"K":7,"L":8,"M":11,"N":10,"O":10,"P":12,"Q":13}
screens=[]; n=0
for code,title,names in G:
    for name in names.split("|"):
        n+=1
        screens.append({"id":n,"group":code,"groupTitle":title,"batch":BATCH[code],"name":name})
assert n==338, n
(ROOT/"screens.json").write_text(json.dumps(screens,ensure_ascii=False,indent=1))
md=["# ULTRON Ultimate — Screen Inventory (338 screens)","","Generated from the master prompt Part 6. Every screen is a separate route in the app: `#/screen/<id>`.",""]
for code,title,names in G:
    items=[s for s in screens if s["group"]==code]
    md += [f"## Group {code} — {title} ({len(items)} screens, Batch {BATCH[code]})",""]
    md += [f"- {s['id']:03d}. {s['name']} — `#/screen/{s['id']}`" for s in items]
    md.append("")
(ROOT/"docs"/"SCREEN_INVENTORY.md").write_text("\n".join(md))
print("screens",n,"groups",len(G))
for code,title,names in G: print(code,len(names.split("|")),title)
