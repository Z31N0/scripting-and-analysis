# Conditional loops and their exceptions
## Conditionals
Conditionals allow you, the programmer, to allow your program to make decisions: As if your program has the choice between taking the left-hand road or the right-hand road based upon certain conditions.
Built within Python are a set of “operators” that are used to ask mathematical questions.
- `>` and `<` symbols are probably quite familiar to you.
- `>=` denotes “greater than or equal to.”
- `<=` denotes “less than or equal to.”
- `==` denotes “equals, though do notice the double equal sign! A single equal sign would assign a value. Double equal signs are used to compare variables.
- `!=` denotes “not equal to.
Conditional statements compare a left-hand term to a right-hand term.
### if-statement
In your terminal window, type `code compare.py`. This will create a brand new file called “compare.”
In the text editor window, begin with the following:
```python
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
```
Notice how your program takes the input of the user for both x and y, casting them as integers and saving them into their respective x and y variables. Then, the if statement compares x and y. If the condition of `x < y` is met, the `print` statement is executed.
`if` statements use `bool` or boolean values (true or false) to decide whether or not to execute. If the statement of `x > y` is true, the compiler will register it as `true` and execute the code.

### Control Flow, elif, and else
Further revise your code as follows:
```python
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
if x > y:
    print("x is greater than y")
if x == y:
    print("x is equal to y")
```
Notice how you are providing a series of if statements. First, the first if statement is evaluated. Then, the second if statement runs its evaluation. Finally, the last if statement runs its evaluation. This flow of decisions is called “control flow.”

Our code can be represented as follows:
<div class="mermaid" data-original-code="flowchart TD
    A([start]) --> B{x < y}
    B -- True --> C[&quot;#quot;x is less than y#quot;&quot;]
    C --> D{x > y}
    D -- True --> E[&quot;#quot;x is greater than y#quot;&quot;]
    E --> F{x == y}
    F -- True --> G[&quot;#quot;x is equal to y#quot;&quot;]
    G --> H([stop])
    B -- False --> D
    D -- False --> F
    F -- False --> H
    " data-processed="true"><svg aria-roledescription="flowchart-v2" role="graphics-document document" viewBox="-8 -8 244.265625 905.203125" style="max-width: 244.265625px;" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" width="100%" id="mermaid-1738853244801"><style>#mermaid-1738853244801{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;fill:#ccc;}#mermaid-1738853244801 .error-icon{fill:#a44141;}#mermaid-1738853244801 .error-text{fill:#ddd;stroke:#ddd;}#mermaid-1738853244801 .edge-thickness-normal{stroke-width:2px;}#mermaid-1738853244801 .edge-thickness-thick{stroke-width:3.5px;}#mermaid-1738853244801 .edge-pattern-solid{stroke-dasharray:0;}#mermaid-1738853244801 .edge-pattern-dashed{stroke-dasharray:3;}#mermaid-1738853244801 .edge-pattern-dotted{stroke-dasharray:2;}#mermaid-1738853244801 .marker{fill:lightgrey;stroke:lightgrey;}#mermaid-1738853244801 .marker.cross{stroke:lightgrey;}#mermaid-1738853244801 svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;}#mermaid-1738853244801 .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#ccc;}#mermaid-1738853244801 .cluster-label text{fill:#F9FFFE;}#mermaid-1738853244801 .cluster-label span,#mermaid-1738853244801 p{color:#F9FFFE;}#mermaid-1738853244801 .label text,#mermaid-1738853244801 span,#mermaid-1738853244801 p{fill:#ccc;color:#ccc;}#mermaid-1738853244801 .node rect,#mermaid-1738853244801 .node circle,#mermaid-1738853244801 .node ellipse,#mermaid-1738853244801 .node polygon,#mermaid-1738853244801 .node path{fill:#1f2020;stroke:#81B1DB;stroke-width:1px;}#mermaid-1738853244801 .flowchart-label text{text-anchor:middle;}#mermaid-1738853244801 .node .label{text-align:center;}#mermaid-1738853244801 .node.clickable{cursor:pointer;}#mermaid-1738853244801 .arrowheadPath{fill:lightgrey;}#mermaid-1738853244801 .edgePath .path{stroke:lightgrey;stroke-width:2.0px;}#mermaid-1738853244801 .flowchart-link{stroke:lightgrey;fill:none;}#mermaid-1738853244801 .edgeLabel{background-color:hsl(0, 0%, 34.4117647059%);text-align:center;}#mermaid-1738853244801 .edgeLabel rect{opacity:0.5;background-color:hsl(0, 0%, 34.4117647059%);fill:hsl(0, 0%, 34.4117647059%);}#mermaid-1738853244801 .labelBkg{background-color:rgba(87.75, 87.75, 87.75, 0.5);}#mermaid-1738853244801 .cluster rect{fill:hsl(180, 1.5873015873%, 28.3529411765%);stroke:rgba(255, 255, 255, 0.25);stroke-width:1px;}#mermaid-1738853244801 .cluster text{fill:#F9FFFE;}#mermaid-1738853244801 .cluster span,#mermaid-1738853244801 p{color:#F9FFFE;}#mermaid-1738853244801 div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(20, 1.5873015873%, 12.3529411765%);border:1px solid rgba(255, 255, 255, 0.25);border-radius:2px;pointer-events:none;z-index:100;}#mermaid-1738853244801 .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#ccc;}#mermaid-1738853244801 :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}</style><g><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="10" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointEnd"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 0 L 10 5 L 0 10 z"></path></marker><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="0" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointStart"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 5 L 10 10 L 10 0 z"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="11" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleEnd"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="-1" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleStart"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="12" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossEnd"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="-1" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossStart"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-A LE-B" id="L-A-B-0" d="M144.08203125,39L144.08203125,43.166666666666664C144.08203125,47.333333333333336,144.08203125,55.666666666666664,144.16536458333334,64.08333333333333C144.24869791666666,72.5,144.41536458333334,81,144.49869791666666,85.25L144.58203125,89.5"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-C" id="L-B-C-0" d="M126.00356541213958,158.85903416213958L119.14229409344965,168.03877846844964C112.28102277475972,177.2185227747597,98.55848013737985,195.57801138737986,91.69720881868993,210.9244223603566C84.8359375,226.27083333333334,84.8359375,238.60416666666666,84.8359375,244.77083333333334L84.8359375,250.9375"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-C LE-D" id="L-C-D-0" d="M84.8359375,289.9375L84.8359375,294.1041666666667C84.8359375,298.2708333333333,84.8359375,306.6041666666667,91.40740671318513,318.40704641181486C97.97887592637022,330.2099261569631,111.12181435274044,345.4823523139262,117.69328356592557,353.1185653924078L124.26475277911068,360.75477847088933"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-D LE-E" id="L-D-E-0" d="M124.86706015731032,408.66002890731033L117.10015429775859,418.02919075609196C109.3332484382069,427.39835260487354,93.79943671910344,446.1366763024368,86.03253085955173,461.67250481788506C78.265625,477.2083333333333,78.265625,489.5416666666667,78.265625,495.7083333333333L78.265625,501.875"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-E LE-F" id="L-E-F-0" d="M78.265625,540.875L78.265625,545.0416666666666C78.265625,549.2083333333334,78.265625,557.5416666666666,85.51688336826147,569.7598093400719C92.76814173652296,581.9779520134771,107.2706584730459,598.080904026954,114.52191684130737,606.1323800336926L121.77317520956885,614.1838560404311"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-F LE-G" id="L-F-G-0" d="M125.02952948744584,668.1506232374459L118.50507665620488,677.4927068645383C111.9806238249639,686.8347904916305,98.93171816248196,705.5189577458153,92.40726533124098,721.0277080395743C85.8828125,736.5364583333334,85.8828125,748.8697916666666,85.8828125,755.0364583333334L85.8828125,761.203125"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-G LE-H" id="L-G-H-0" d="M85.8828125,800.203125L85.8828125,804.3697916666666C85.8828125,808.5364583333334,85.8828125,816.8697916666666,91.33217755149813,825.203125C96.78154260299625,833.5364583333334,107.68027270599252,841.8697916666666,113.12963775749064,846.0364583333334L118.57900280898876,850.203125"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-D" id="L-B-D-0" d="M163.16049708786042,158.85903416213958L169.85510173988368,168.03877846844964C176.54970639190697,177.2185227747597,189.93891569595348,195.57801138737986,196.63352034797674,214.1744223603566C203.328125,232.77083333333334,203.328125,251.60416666666666,203.328125,268.4375C203.328125,285.2708333333333,203.328125,300.1041666666667,196.92332245348155,315.15704641181486C190.5185199069631,330.2099261569631,177.70891481392619,345.4823523139262,171.30411226740776,353.1185653924078L164.8993097208893,360.75477847088933"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-D LE-F" id="L-D-F-0" d="M164.29700234268967,408.66002890731033L171.89724153557472,418.02919075609196C179.49748072845978,427.39835260487354,194.6979591142299,446.1366763024368,202.29819830711494,464.92250481788506C209.8984375,483.7083333333333,209.8984375,502.5416666666667,209.8984375,519.375C209.8984375,536.2083333333334,209.8984375,551.0416666666666,202.8138457984052,566.5098093400719C195.72925409681037,581.9779520134771,181.56007069362076,598.080904026954,174.47547899202596,606.1323800336926L167.39088729043115,614.1838560404311"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-F LE-H" id="L-F-H-0" d="M164.13453301255416,668.1506232374459L170.49231917712845,677.4927068645383C176.85010534170274,686.8347904916305,189.5656776708514,705.5189577458153,195.92346383542568,724.2777080395743C202.28125,743.0364583333334,202.28125,761.8697916666666,202.28125,778.703125C202.28125,795.5364583333334,202.28125,810.3697916666666,196.83188494850188,821.953125C191.38251989700373,833.5364583333334,180.4837897940075,841.8697916666666,175.03442474250937,846.0364583333334L169.58505969101122,850.203125"></path></g><g class="edgeLabels"><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(84.8359375, 213.9375)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(78.265625, 464.875)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(85.8828125, 724.203125)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(203.328125, 270.4375)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g><g transform="translate(209.8984375, 521.375)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g><g transform="translate(202.28125, 780.703125)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g></g><g class="nodes"><g transform="translate(144.08203125, 19.5)" id="flowchart-A-40" class="node default default flowchart-label"><rect height="39" width="58.546875" y="-19.5" x="-29.2734375" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-16.8984375, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.796875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">start</span></div></foreignObject></g></g><g transform="translate(144.08203125, 132.96875)" id="flowchart-B-41" class="node default flowchart-label"><polygon style="" transform="translate(-43.96875,43.96875)" class="label-container" points="43.96875,0 87.9375,-43.96875 43.96875,-87.9375 0,-43.96875"></polygon><g transform="translate(-16.96875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.9375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x &lt; y</span></div></foreignObject></g></g><g transform="translate(84.8359375, 270.4375)" id="flowchart-C-43" class="node default flowchart-label"><rect height="39" width="130.25" y="-19.5" x="-65.125" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-57.625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="115.25"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is less than y"</span></div></foreignObject></g></g><g transform="translate(144.08203125, 383.90625)" id="flowchart-D-45" class="node default flowchart-label"><polygon style="" transform="translate(-43.96875,43.96875)" class="label-container" points="43.96875,0 87.9375,-43.96875 43.96875,-87.9375 0,-43.96875"></polygon><g transform="translate(-16.96875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.9375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x &gt; y</span></div></foreignObject></g></g><g transform="translate(78.265625, 521.375)" id="flowchart-E-47" class="node default default flowchart-label"><rect height="39" width="156.53125" y="-19.5" x="-78.265625" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-70.765625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="141.53125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is greater than y"</span></div></foreignObject></g></g><g transform="translate(144.08203125, 639.0390625)" id="flowchart-F-49" class="node default default flowchart-label"><polygon style="" transform="translate(-48.1640625,48.1640625)" class="label-container" points="48.1640625,0 96.328125,-48.1640625 48.1640625,-96.328125 0,-48.1640625"></polygon><g transform="translate(-21.1640625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="42.328125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x == y</span></div></foreignObject></g></g><g transform="translate(85.8828125, 780.703125)" id="flowchart-G-51" class="node default default flowchart-label"><rect height="39" width="126.0625" y="-19.5" x="-63.03125" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-55.53125, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="111.0625"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is equal to y"</span></div></foreignObject></g></g><g transform="translate(144.08203125, 869.703125)" id="flowchart-H-53" class="node default default flowchart-label"><rect height="39" width="55.078125" y="-19.5" x="-27.5390625" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-15.1640625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="30.328125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">stop</span></div></foreignObject></g></g></g></g></g></svg>
    </div>
This program can be improved by not asking three consecutive questions. After all, not all three questions can have an outcome of true! Revise your program as follows:

```python
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
elif x == y:
    print("x is equal to y")
```
Notice how the use of `elif` allows the program to make fewer decisions. First, the `if` statement is evaluated. If this statement is found to be true, all the `elif` statements will not be run at all. However, if the `if` statement is evaluated and found to be false, the first `elif` will be evaluated. If this is true, it will not run the final evaluation.

Our code can be represented as follows:
<div class="mermaid" data-original-code="flowchart TD
    A([start]) --> B{x < y}
    B -- True --> C[&quot;#quot;x is less than y#quot;&quot;]
    B -- False --> D{x > y}
    D -- True --> E[&quot;#quot;x is greater than y#quot;&quot;]
    D -- False --> F{x == y}
    F -- True --> G[&quot;#quot;x is equal to y#quot;&quot;]
    G --> H([stop])
    F -- False --> H
    C --> H
    E --> H
    " data-processed="true"><svg aria-roledescription="flowchart-v2" role="graphics-document document" viewBox="-8 -8 600.578125 727.203125" style="max-width: 600.578125px;" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" width="100%" id="mermaid-1738853244804"><style>#mermaid-1738853244804{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;fill:#ccc;}#mermaid-1738853244804 .error-icon{fill:#a44141;}#mermaid-1738853244804 .error-text{fill:#ddd;stroke:#ddd;}#mermaid-1738853244804 .edge-thickness-normal{stroke-width:2px;}#mermaid-1738853244804 .edge-thickness-thick{stroke-width:3.5px;}#mermaid-1738853244804 .edge-pattern-solid{stroke-dasharray:0;}#mermaid-1738853244804 .edge-pattern-dashed{stroke-dasharray:3;}#mermaid-1738853244804 .edge-pattern-dotted{stroke-dasharray:2;}#mermaid-1738853244804 .marker{fill:lightgrey;stroke:lightgrey;}#mermaid-1738853244804 .marker.cross{stroke:lightgrey;}#mermaid-1738853244804 svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;}#mermaid-1738853244804 .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#ccc;}#mermaid-1738853244804 .cluster-label text{fill:#F9FFFE;}#mermaid-1738853244804 .cluster-label span,#mermaid-1738853244804 p{color:#F9FFFE;}#mermaid-1738853244804 .label text,#mermaid-1738853244804 span,#mermaid-1738853244804 p{fill:#ccc;color:#ccc;}#mermaid-1738853244804 .node rect,#mermaid-1738853244804 .node circle,#mermaid-1738853244804 .node ellipse,#mermaid-1738853244804 .node polygon,#mermaid-1738853244804 .node path{fill:#1f2020;stroke:#81B1DB;stroke-width:1px;}#mermaid-1738853244804 .flowchart-label text{text-anchor:middle;}#mermaid-1738853244804 .node .label{text-align:center;}#mermaid-1738853244804 .node.clickable{cursor:pointer;}#mermaid-1738853244804 .arrowheadPath{fill:lightgrey;}#mermaid-1738853244804 .edgePath .path{stroke:lightgrey;stroke-width:2.0px;}#mermaid-1738853244804 .flowchart-link{stroke:lightgrey;fill:none;}#mermaid-1738853244804 .edgeLabel{background-color:hsl(0, 0%, 34.4117647059%);text-align:center;}#mermaid-1738853244804 .edgeLabel rect{opacity:0.5;background-color:hsl(0, 0%, 34.4117647059%);fill:hsl(0, 0%, 34.4117647059%);}#mermaid-1738853244804 .labelBkg{background-color:rgba(87.75, 87.75, 87.75, 0.5);}#mermaid-1738853244804 .cluster rect{fill:hsl(180, 1.5873015873%, 28.3529411765%);stroke:rgba(255, 255, 255, 0.25);stroke-width:1px;}#mermaid-1738853244804 .cluster text{fill:#F9FFFE;}#mermaid-1738853244804 .cluster span,#mermaid-1738853244804 p{color:#F9FFFE;}#mermaid-1738853244804 div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(20, 1.5873015873%, 12.3529411765%);border:1px solid rgba(255, 255, 255, 0.25);border-radius:2px;pointer-events:none;z-index:100;}#mermaid-1738853244804 .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#ccc;}#mermaid-1738853244804 :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}</style><g><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="10" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointEnd"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 0 L 10 5 L 0 10 z"></path></marker><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="0" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointStart"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 5 L 10 10 L 10 0 z"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="11" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleEnd"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="-1" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleStart"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="12" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossEnd"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="-1" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossStart"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-A LE-B" id="L-A-B-0" d="M315.66796875,39L315.66796875,43.166666666666664C315.66796875,47.333333333333336,315.66796875,55.666666666666664,315.7513020833333,64.08333333333333C315.8346354166667,72.5,316.0013020833333,81,316.0846354166667,85.25L316.16796875,89.5"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-C" id="L-B-C-0" d="M282.9381897281187,144.20772097811872L246.6359914400989,155.82935081509893C210.33379315207912,167.45098065207915,137.72939657603956,190.69424032603956,101.42719828801978,215.81066182968644C65.125,240.92708333333334,65.125,267.9166666666667,65.125,294.90625C65.125,321.8958333333333,65.125,348.8854166666667,65.125,376.57421875C65.125,404.2630208333333,65.125,432.6510416666667,65.125,461.0390625C65.125,489.4270833333333,65.125,517.8151041666666,65.125,538.17578125C65.125,558.5364583333334,65.125,570.8697916666666,65.125,577.0364583333334L65.125,583.203125"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-D" id="L-B-D-0" d="M340.09836841360317,153.5071003363968L352.14252055300267,163.578833613664C364.18667269240206,173.65056689093117,388.27497697120106,193.7940334454656,400.40246244393387,210.11576672273281C412.5299479166667,226.4375,412.6966145833333,238.9375,412.7799479166667,245.1875L412.86328125,251.4375"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-D LE-E" id="L-D-E-0" d="M384.0557151869188,310.5674339369188L363.1323668224324,321.45202828076566C342.2090184579459,332.3366226246125,300.362321728973,354.1058113123063,279.43897336448646,379.18441607281983C258.515625,404.2630208333333,258.515625,432.6510416666667,258.515625,461.0390625C258.515625,489.4270833333333,258.515625,517.8151041666666,258.515625,538.17578125C258.515625,558.5364583333334,258.515625,570.8697916666666,258.515625,577.0364583333334L258.515625,583.203125"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-D LE-F" id="L-D-F-0" d="M436.6749062444707,315.5633750055293L448.56437499539226,325.61531250460774C460.45384374631385,335.6672500036862,484.2327812481569,355.7711250018431,496.2055833324118,372.0730625009216C508.1783854166667,388.375,508.3450520833333,400.875,508.4283854166667,407.125L508.51171875,413.375"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-F LE-G" id="L-F-G-0" d="M488.95921698744587,490.15062323744587L482.4347641562049,499.4927068645382C475.9103113249639,508.8347904916306,462.86140566248196,527.5189577458153,456.336952831241,543.0277080395743C449.8125,558.5364583333334,449.8125,570.8697916666666,449.8125,577.0364583333334L449.8125,583.203125"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-G LE-H" id="L-G-H-0" d="M449.8125,622.203125L449.8125,626.3697916666666C449.8125,630.5364583333334,449.8125,638.8697916666666,438.4609375,648.3177210957282C427.109375,657.7656505247896,404.40625,668.3281760495794,393.0546875,673.6094388119742L381.703125,678.890701574369"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-F LE-H" id="L-F-H-0" d="M528.0642205125541,490.15062323744587L534.4220066771285,499.4927068645382C540.7797928417027,508.8347904916306,553.4953651708514,527.5189577458153,559.8531513354257,546.2777080395743C566.2109375,565.0364583333334,566.2109375,583.8697916666666,566.2109375,600.703125C566.2109375,617.5364583333334,566.2109375,632.3697916666666,535.4596354166666,646.2399037930145C504.7083333333333,660.1100159193624,443.2057291666667,673.0169068387247,412.4544270833333,679.4703522984058L381.703125,685.9237977580871"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-C LE-H" id="L-C-H-0" d="M65.125,622.203125L65.125,626.3697916666666C65.125,630.5364583333334,65.125,638.8697916666666,108.70833333333333,649.7464798666108C152.29166666666666,660.623168066555,239.45833333333334,674.0432111331098,283.0416666666667,680.7532326663874L326.625,687.4632541996648"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-E LE-H" id="L-E-H-0" d="M258.515625,622.203125L258.515625,626.3697916666666C258.515625,630.5364583333334,258.515625,638.8697916666666,269.8671875,648.3177210957282C281.21875,657.7656505247896,303.921875,668.3281760495794,315.2734375,673.6094388119742L326.625,678.890701574369"></path></g><g class="edgeLabels"><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(65.125, 375.875)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g transform="translate(412.36328125, 213.9375)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g><g transform="translate(258.515625, 461.0390625)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g transform="translate(508.01171875, 375.875)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g><g transform="translate(449.8125, 546.203125)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(566.2109375, 602.703125)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g></g><g class="nodes"><g transform="translate(315.66796875, 19.5)" id="flowchart-A-100" class="node default flowchart-label"><rect height="39" width="58.546875" y="-19.5" x="-29.2734375" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-16.8984375, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.796875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">start</span></div></foreignObject></g></g><g transform="translate(315.66796875, 132.96875)" id="flowchart-B-101" class="node default flowchart-label"><polygon style="" transform="translate(-43.96875,43.96875)" class="label-container" points="43.96875,0 87.9375,-43.96875 43.96875,-87.9375 0,-43.96875"></polygon><g transform="translate(-16.96875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.9375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x &lt; y</span></div></foreignObject></g></g><g transform="translate(65.125, 602.703125)" id="flowchart-C-103" class="node default default flowchart-label"><rect height="39" width="130.25" y="-19.5" x="-65.125" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-57.625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="115.25"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is less than y"</span></div></foreignObject></g></g><g transform="translate(412.36328125, 294.90625)" id="flowchart-D-105" class="node default default flowchart-label"><polygon style="" transform="translate(-43.96875,43.96875)" class="label-container" points="43.96875,0 87.9375,-43.96875 43.96875,-87.9375 0,-43.96875"></polygon><g transform="translate(-16.96875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.9375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x &gt; y</span></div></foreignObject></g></g><g transform="translate(258.515625, 602.703125)" id="flowchart-E-107" class="node default default flowchart-label"><rect height="39" width="156.53125" y="-19.5" x="-78.265625" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-70.765625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="141.53125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is greater than y"</span></div></foreignObject></g></g><g transform="translate(508.01171875, 461.0390625)" id="flowchart-F-109" class="node default default flowchart-label"><polygon style="" transform="translate(-48.1640625,48.1640625)" class="label-container" points="48.1640625,0 96.328125,-48.1640625 48.1640625,-96.328125 0,-48.1640625"></polygon><g transform="translate(-21.1640625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="42.328125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x == y</span></div></foreignObject></g></g><g transform="translate(449.8125, 602.703125)" id="flowchart-G-111" class="node default default flowchart-label"><rect height="39" width="126.0625" y="-19.5" x="-63.03125" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-55.53125, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="111.0625"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is equal to y"</span></div></foreignObject></g></g><g transform="translate(354.1640625, 691.703125)" id="flowchart-H-113" class="node default default flowchart-label"><rect height="39" width="55.078125" y="-19.5" x="-27.5390625" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-15.1640625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="30.328125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">stop</span></div></foreignObject></g></g></g></g></g></svg>
    </div>
While your computer may not notice a difference speed-wise between our first program and this revised program, consider how an online server running billions or trillions of these types of calculations each day could definitely be impacted by such a small coding decision.
There is one final improvement we can make to our program. Notice how logically elif x == y is not a necessary evaluation to run. After all, if logically x is not less than y AND x is not greater than y, x MUST equal y. Therefore, we don’t have to run elif x == y. We can create a “catch-all,” default outcome using an else statement. We can revise as follows:

```python
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x is equal to y")
```
Notice how the relative complexity of this program has decreased through our revision.

Our code can be represented as follows:
<div class="mermaid" data-original-code="flowchart TD
    A([start]) --> B{x < y}
    B -- True --> C[&quot;#quot;x is less than y#quot;&quot;]
    B -- False --> D{x > y}
    D -- True --> E[&quot;#quot;x is greater than y#quot;&quot;]
    D -- False --> F[&quot;#quot;x is equal to y#quot;&quot;]
    F --> G([stop])
    C --> G
    E --> G
    " data-processed="true"><svg aria-roledescription="flowchart-v2" role="graphics-document document" viewBox="-8 -8 528.84375 556.875" style="max-width: 528.84375px;" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" width="100%" id="mermaid-1738853244806"><style>#mermaid-1738853244806{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;fill:#ccc;}#mermaid-1738853244806 .error-icon{fill:#a44141;}#mermaid-1738853244806 .error-text{fill:#ddd;stroke:#ddd;}#mermaid-1738853244806 .edge-thickness-normal{stroke-width:2px;}#mermaid-1738853244806 .edge-thickness-thick{stroke-width:3.5px;}#mermaid-1738853244806 .edge-pattern-solid{stroke-dasharray:0;}#mermaid-1738853244806 .edge-pattern-dashed{stroke-dasharray:3;}#mermaid-1738853244806 .edge-pattern-dotted{stroke-dasharray:2;}#mermaid-1738853244806 .marker{fill:lightgrey;stroke:lightgrey;}#mermaid-1738853244806 .marker.cross{stroke:lightgrey;}#mermaid-1738853244806 svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;}#mermaid-1738853244806 .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#ccc;}#mermaid-1738853244806 .cluster-label text{fill:#F9FFFE;}#mermaid-1738853244806 .cluster-label span,#mermaid-1738853244806 p{color:#F9FFFE;}#mermaid-1738853244806 .label text,#mermaid-1738853244806 span,#mermaid-1738853244806 p{fill:#ccc;color:#ccc;}#mermaid-1738853244806 .node rect,#mermaid-1738853244806 .node circle,#mermaid-1738853244806 .node ellipse,#mermaid-1738853244806 .node polygon,#mermaid-1738853244806 .node path{fill:#1f2020;stroke:#81B1DB;stroke-width:1px;}#mermaid-1738853244806 .flowchart-label text{text-anchor:middle;}#mermaid-1738853244806 .node .label{text-align:center;}#mermaid-1738853244806 .node.clickable{cursor:pointer;}#mermaid-1738853244806 .arrowheadPath{fill:lightgrey;}#mermaid-1738853244806 .edgePath .path{stroke:lightgrey;stroke-width:2.0px;}#mermaid-1738853244806 .flowchart-link{stroke:lightgrey;fill:none;}#mermaid-1738853244806 .edgeLabel{background-color:hsl(0, 0%, 34.4117647059%);text-align:center;}#mermaid-1738853244806 .edgeLabel rect{opacity:0.5;background-color:hsl(0, 0%, 34.4117647059%);fill:hsl(0, 0%, 34.4117647059%);}#mermaid-1738853244806 .labelBkg{background-color:rgba(87.75, 87.75, 87.75, 0.5);}#mermaid-1738853244806 .cluster rect{fill:hsl(180, 1.5873015873%, 28.3529411765%);stroke:rgba(255, 255, 255, 0.25);stroke-width:1px;}#mermaid-1738853244806 .cluster text{fill:#F9FFFE;}#mermaid-1738853244806 .cluster span,#mermaid-1738853244806 p{color:#F9FFFE;}#mermaid-1738853244806 div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(20, 1.5873015873%, 12.3529411765%);border:1px solid rgba(255, 255, 255, 0.25);border-radius:2px;pointer-events:none;z-index:100;}#mermaid-1738853244806 .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#ccc;}#mermaid-1738853244806 :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}</style><g><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="10" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointEnd"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 0 L 10 5 L 0 10 z"></path></marker><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="0" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointStart"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 5 L 10 10 L 10 0 z"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="11" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleEnd"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="-1" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleStart"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="12" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossEnd"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="-1" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossStart"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-A LE-B" id="L-A-B-0" d="M257.46875,39L257.46875,43.166666666666664C257.46875,47.333333333333336,257.46875,55.666666666666664,257.5520833333333,64.08333333333333C257.6354166666667,72.5,257.8020833333333,81,257.8854166666667,85.25L257.96875,89.5"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-C" id="L-B-C-0" d="M227.02572961925452,146.49447961925452L200.0422746827121,157.73498301604545C173.0588197461697,168.97548641283635,119.09190987308484,191.45649320641817,92.10845493654243,216.19178826987573C65.125,240.92708333333334,65.125,267.9166666666667,65.125,294.90625C65.125,321.8958333333333,65.125,348.8854166666667,65.125,368.546875C65.125,388.2083333333333,65.125,400.5416666666667,65.125,406.7083333333333L65.125,412.875"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-D" id="L-B-D-0" d="M281.89914966360317,153.5071003363968L293.9433018030026,163.578833613664C305.9874539424021,173.65056689093117,330.07575822120106,193.7940334454656,342.20324369393387,210.11576672273281C354.3307291666667,226.4375,354.4973958333333,238.9375,354.5807291666667,245.1875L354.6640625,251.4375"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-D LE-E" id="L-D-E-0" d="M330.8524375055293,315.5633750055293L318.79630208794106,325.61531250460774C306.74016667035283,335.6672500036862,282.6278958351764,355.7711250018431,270.5717604175882,371.9897291675882C258.515625,388.2083333333333,258.515625,400.5416666666667,258.515625,406.7083333333333L258.515625,412.875"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-D LE-F" id="L-D-F-0" d="M378.4756874944707,315.5633750055293L390.36515624539226,325.61531250460774C402.25462499631385,335.6672500036862,426.0335624981569,355.7711250018431,437.9230312490784,371.9897291675882C449.8125,388.2083333333333,449.8125,400.5416666666667,449.8125,406.7083333333333L449.8125,412.875"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-F LE-G" id="L-F-G-0" d="M449.8125,451.875L449.8125,456.0416666666667C449.8125,460.2083333333333,449.8125,468.5416666666667,422.51953125,479.0572980478641C395.2265625,489.5729294290615,340.640625,502.27085885812306,313.34765625,508.6198235726538L286.0546875,514.9687882871846"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-C LE-G" id="L-C-G-0" d="M65.125,451.875L65.125,456.0416666666667C65.125,460.2083333333333,65.125,468.5416666666667,92.76692708333333,479.0688575583744C120.40885416666667,489.59604845008215,175.69270833333334,502.31709690016424,203.33463541666666,508.67762112520535L230.9765625,515.0381453502464"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-E LE-G" id="L-E-G-0" d="M258.515625,451.875L258.515625,456.0416666666667C258.515625,460.2083333333333,258.515625,468.5416666666667,258.515625,476.875C258.515625,485.2083333333333,258.515625,493.5416666666667,258.515625,497.7083333333333L258.515625,501.875"></path></g><g class="edgeLabels"><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(65.125, 294.90625)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g transform="translate(354.1640625, 213.9375)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g><g transform="translate(258.515625, 375.875)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g transform="translate(449.8125, 375.875)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g></g><g class="nodes"><g transform="translate(257.46875, 19.5)" id="flowchart-A-152" class="node default default flowchart-label"><rect height="39" width="58.546875" y="-19.5" x="-29.2734375" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-16.8984375, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.796875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">start</span></div></foreignObject></g></g><g transform="translate(257.46875, 132.96875)" id="flowchart-B-153" class="node default default flowchart-label"><polygon style="" transform="translate(-43.96875,43.96875)" class="label-container" points="43.96875,0 87.9375,-43.96875 43.96875,-87.9375 0,-43.96875"></polygon><g transform="translate(-16.96875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.9375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x &lt; y</span></div></foreignObject></g></g><g transform="translate(65.125, 432.375)" id="flowchart-C-155" class="node default default flowchart-label"><rect height="39" width="130.25" y="-19.5" x="-65.125" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-57.625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="115.25"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is less than y"</span></div></foreignObject></g></g><g transform="translate(354.1640625, 294.90625)" id="flowchart-D-157" class="node default default flowchart-label"><polygon style="" transform="translate(-43.96875,43.96875)" class="label-container" points="43.96875,0 87.9375,-43.96875 43.96875,-87.9375 0,-43.96875"></polygon><g transform="translate(-16.96875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.9375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x &gt; y</span></div></foreignObject></g></g><g transform="translate(258.515625, 432.375)" id="flowchart-E-159" class="node default default flowchart-label"><rect height="39" width="156.53125" y="-19.5" x="-78.265625" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-70.765625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="141.53125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is greater than y"</span></div></foreignObject></g></g><g transform="translate(449.8125, 432.375)" id="flowchart-F-161" class="node default flowchart-label"><rect height="39" width="126.0625" y="-19.5" x="-63.03125" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-55.53125, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="111.0625"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is equal to y"</span></div></foreignObject></g></g><g transform="translate(258.515625, 521.375)" id="flowchart-G-163" class="node default default flowchart-label"><rect height="39" width="55.078125" y="-19.5" x="-27.5390625" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-15.1640625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="30.328125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">stop</span></div></foreignObject></g></g></g></g></g></svg></div>

### or
`or` allows your program to decide between one or more alternatives. For example, we could further edit our program as follows:

```python
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y or x > y:
    print("x is not equal to y")
else:
    print("x is equal to y")
```
Notice that the result of our program is the same, but the complexity is decreased. The efficiency of our code is increased.

At this point, our code is pretty great. However, could the design be further improved? We could further edit our code as follows:

```python
x = int(input("What's x? "))
y = int(input("What's y? "))

if x != y:
    print("x is not equal to y")
else:
    print("x is equal to y")
```
Notice how we removed the or entirely and simply asked, “Is x not equal to y?” We ask one and only one question. Very efficient!

For the purpose of illustration, we could also change our code as follows:

```python
x = int(input("What's x? "))
y = int(input("What's y? "))

if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")
```
Notice that the `==` operator evaluates if what is on the left and right are equal to one another. The use of double equal signs is very important. If you use only one equal sign, an error will likely be thrown by the compiler.

Our code can be illustrated as follows:
<div class="mermaid" data-original-code="flowchart TD
    A([start]) --> B{x == y}
    B -- True --> C[&quot;#quot;x is equal to y#quot;&quot;]
    B -- False --> E[&quot;#quot;x is not equal to y#quot;&quot;]
    C --> F([stop])
    E --> F
    " data-processed="true"><svg aria-roledescription="flowchart-v2" role="graphics-document document" viewBox="-8 -8 346.609375 403.328125" style="max-width: 346.609375px;" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" width="100%" id="mermaid-1738853244809"><style>#mermaid-1738853244809{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;fill:#ccc;}#mermaid-1738853244809 .error-icon{fill:#a44141;}#mermaid-1738853244809 .error-text{fill:#ddd;stroke:#ddd;}#mermaid-1738853244809 .edge-thickness-normal{stroke-width:2px;}#mermaid-1738853244809 .edge-thickness-thick{stroke-width:3.5px;}#mermaid-1738853244809 .edge-pattern-solid{stroke-dasharray:0;}#mermaid-1738853244809 .edge-pattern-dashed{stroke-dasharray:3;}#mermaid-1738853244809 .edge-pattern-dotted{stroke-dasharray:2;}#mermaid-1738853244809 .marker{fill:lightgrey;stroke:lightgrey;}#mermaid-1738853244809 .marker.cross{stroke:lightgrey;}#mermaid-1738853244809 svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;}#mermaid-1738853244809 .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#ccc;}#mermaid-1738853244809 .cluster-label text{fill:#F9FFFE;}#mermaid-1738853244809 .cluster-label span,#mermaid-1738853244809 p{color:#F9FFFE;}#mermaid-1738853244809 .label text,#mermaid-1738853244809 span,#mermaid-1738853244809 p{fill:#ccc;color:#ccc;}#mermaid-1738853244809 .node rect,#mermaid-1738853244809 .node circle,#mermaid-1738853244809 .node ellipse,#mermaid-1738853244809 .node polygon,#mermaid-1738853244809 .node path{fill:#1f2020;stroke:#81B1DB;stroke-width:1px;}#mermaid-1738853244809 .flowchart-label text{text-anchor:middle;}#mermaid-1738853244809 .node .label{text-align:center;}#mermaid-1738853244809 .node.clickable{cursor:pointer;}#mermaid-1738853244809 .arrowheadPath{fill:lightgrey;}#mermaid-1738853244809 .edgePath .path{stroke:lightgrey;stroke-width:2.0px;}#mermaid-1738853244809 .flowchart-link{stroke:lightgrey;fill:none;}#mermaid-1738853244809 .edgeLabel{background-color:hsl(0, 0%, 34.4117647059%);text-align:center;}#mermaid-1738853244809 .edgeLabel rect{opacity:0.5;background-color:hsl(0, 0%, 34.4117647059%);fill:hsl(0, 0%, 34.4117647059%);}#mermaid-1738853244809 .labelBkg{background-color:rgba(87.75, 87.75, 87.75, 0.5);}#mermaid-1738853244809 .cluster rect{fill:hsl(180, 1.5873015873%, 28.3529411765%);stroke:rgba(255, 255, 255, 0.25);stroke-width:1px;}#mermaid-1738853244809 .cluster text{fill:#F9FFFE;}#mermaid-1738853244809 .cluster span,#mermaid-1738853244809 p{color:#F9FFFE;}#mermaid-1738853244809 div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(20, 1.5873015873%, 12.3529411765%);border:1px solid rgba(255, 255, 255, 0.25);border-radius:2px;pointer-events:none;z-index:100;}#mermaid-1738853244809 .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#ccc;}#mermaid-1738853244809 :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}</style><g><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="10" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointEnd"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 0 L 10 5 L 0 10 z"></path></marker><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="0" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointStart"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 5 L 10 10 L 10 0 z"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="11" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleEnd"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="-1" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleStart"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="12" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossEnd"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="-1" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossStart"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-A LE-B" id="L-A-B-0" d="M158.18359375,39L158.18359375,43.166666666666664C158.18359375,47.333333333333336,158.18359375,55.666666666666664,158.26692708333334,64.08333333333333C158.35026041666666,72.5,158.51692708333334,81,158.60026041666666,85.25L158.68359375,89.5"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-C" id="L-B-C-0" d="M133.26758459860596,160.41211584860596L121.56152883217163,170.7314507071716C109.85547306573731,181.0507855657373,86.44336153286865,201.68945528286864,74.73730576643432,218.175456808101C63.03125,234.66145833333334,63.03125,246.99479166666666,63.03125,253.16145833333334L63.03125,259.328125"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-E" id="L-B-E-0" d="M184.09960290139404,160.41211584860596L195.6389920011617,170.7314507071716C207.17838110092939,181.0507855657373,230.25715930046468,201.68945528286864,241.79654840023235,218.175456808101C253.3359375,234.66145833333334,253.3359375,246.99479166666666,253.3359375,253.16145833333334L253.3359375,259.328125"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-C LE-F" id="L-C-F-0" d="M63.03125,298.328125L63.03125,302.4947916666667C63.03125,306.6614583333333,63.03125,314.9947916666667,74.30013020833333,324.43158778582864C85.56901041666667,333.86838390499065,108.10677083333333,344.4086428099813,119.37565104166667,349.67877226247657L130.64453125,354.9489017149719"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-E LE-F" id="L-E-F-0" d="M253.3359375,298.328125L253.3359375,302.4947916666667C253.3359375,306.6614583333333,253.3359375,314.9947916666667,242.06705729166666,324.43158778582864C230.79817708333334,333.86838390499065,208.26041666666666,344.4086428099813,196.99153645833334,349.67877226247657L185.72265625,354.9489017149719"></path></g><g class="edgeLabels"><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(63.03125, 222.328125)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g transform="translate(253.3359375, 222.328125)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g></g><g class="nodes"><g transform="translate(158.18359375, 19.5)" id="flowchart-A-188" class="node default default flowchart-label"><rect height="39" width="58.546875" y="-19.5" x="-29.2734375" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-16.8984375, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.796875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">start</span></div></foreignObject></g></g><g transform="translate(158.18359375, 137.1640625)" id="flowchart-B-189" class="node default flowchart-label"><polygon style="" transform="translate(-48.1640625,48.1640625)" class="label-container" points="48.1640625,0 96.328125,-48.1640625 48.1640625,-96.328125 0,-48.1640625"></polygon><g transform="translate(-21.1640625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="42.328125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">x == y</span></div></foreignObject></g></g><g transform="translate(63.03125, 278.828125)" id="flowchart-C-191" class="node default default flowchart-label"><rect height="39" width="126.0625" y="-19.5" x="-63.03125" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-55.53125, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="111.0625"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is equal to y"</span></div></foreignObject></g></g><g transform="translate(253.3359375, 278.828125)" id="flowchart-E-193" class="node default default flowchart-label"><rect height="39" width="154.546875" y="-19.5" x="-77.2734375" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-69.7734375, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="139.546875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"x is not equal to y"</span></div></foreignObject></g></g><g transform="translate(158.18359375, 367.828125)" id="flowchart-F-195" class="node default default flowchart-label"><rect height="39" width="55.078125" y="-19.5" x="-27.5390625" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-15.1640625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="30.328125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">stop</span></div></foreignObject></g></g></g></g></g></svg></div>

### and
Similar to `or`, `and` can be used within conditional statements.
Execute in the terminal window `code grade.py`. Start your new program as follows:
```python
score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("Grade: A")
elif score >=80 and score < 90:
    print("Grade: B")
elif score >=70 and score < 80:
    print("Grade: C")
elif score >=60 and score < 70:
    print("Grade: D")
else:
    print("Grade: F")
```
Notice that by executing `python grade.py`, you will be able to input a score and get a grade. However, notice how there is potential for bugs.

Typically, we do not want to ever trust our users to input the correct information. We could improve our code as follows:
```python
score = int(input("Score: "))

if 90 <= score <= 100:
    print("Grade: A")
elif 80 <= score < 90:
    print("Grade: B")
elif 70 <= score < 80:
    print("Grade: C")
elif 60 <= score < 70:
    print("Grade: D")
else:
    print("Grade: F")
```
Notice how Python allows you to chain together the operators and conditions in a way quite uncommon to other programming languages.

Still, we can further improve our program:

```python
score = int(input("Score: "))

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")
```
Notice how the program is improved by asking fewer questions. This makes our program easier to read and far more maintainable in the future.

You can learn more in Python’s documentation on [control flow](https://docs.python.org/3/tutorial/controlflow.html).

### Modulo
In mathematics, parity refers to whether a number is either even or odd.
The modulo `%` operator in programming allows one to see if two numbers divide evenly or divide and have a remainder.
For example, 4 % 2 would result in zero, because it evenly divides. However, 3 % 2 does not divide evenly and would result in a number other than zero!
In the terminal window, create a new program by typing `code parity.py`. In the text editor window, type your code as follows:

```python
x = int(input("What's x? "))

if x % 2 == 0:
    print("Even")
else:
    print("Odd")
```
Notice how our users can type in any number 1 or greater to see if it is even or odd.

### Creating Our Own Parity Function
As discussed in our first lecture, you will find it useful to create a function of your own!
We can create our own function to check whether a number is even or odd. Adjust your code as follows:

```python
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


main()
```
Notice that our `if` statement `is_even(x)` works even though there is no operator there. This is because our function returns a `bool` (or boolean), true or false, back to the main function. The `if` statement simply evaluates whether or not `is_even` of `x` is true or false.

### Pythonic
In the programming world, there are types of programming that are called “Pythonic” in nature. That is, there are ways to program that are sometimes only seen in Python programming. Consider the following revision to our program:
```python
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    return True if n % 2 == 0 else False


main()
```
Notice that this return statement in our code is almost like a sentence in English. This is a unique way of coding only seen in Python.

We can further revise our code and make it more and more readable:

```python
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    return n % 2 == 0


main()
```
Notice that the program will evaluate what is happening within the `n % 2 == 0` as either true or false and simply return that to the main function.

### match
Similar to `if`, `elif`, and `else` statements, `match` statements can be used to conditionally run code that matches certain values.
Consider the following program:
```python
name = input("What's your name? ")

if name == "Harry":
    print("Gryffindor")
elif name == "Hermione":
    print("Gryffindor")
elif name == "Ron": 
    print("Gryffindor")
elif name == "Draco":
    print("Slytherin")
else:
    print("Who?")
```
Notice the first three conditional statements print the same response.

We can improve this code slightly with the use of the `or` keyword:
```python
name = input("What's your name? ")

if name == "Harry" or name == "Hermione" or name == "Ron": 
    print("Gryffindor")
elif name == "Draco":
    print("Slytherin")
else:
    print("Who?")
```
Notice the number of `elif` statements has decreased, improving the readability of our code.

Alternatively, we can use `match` statements to map names to houses. Consider the following code:

```python
name = input("What's your name? ")
match name: 
    case "Harry":
        print("Gryffindor")
    case "Hermione":
        print("Gryffindor")
    case "Ron": 
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")
```
Notice the use of the `_` symbol in the last case. This will match with any input, resulting in similar behavior as an `else` statement.

A match statement compares the value following the `match` keyword with each of the values following the `case` keywords. In the event a match is found, the respective indented code section is executed, and the program stops the matching.

We can improve the code:
```python
name = input("What's your name? ")

match name: 
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")
```
Notice, the use of the single vertical bar `|`. Much like the `or` keyword, this allows us to check for multiple values in the same `case` statement.
## Loops
Essentially, loops are a way to do something over and over again.
Begin by typing `code cat.py` in the terminal window.
In the text editor, begin with the following code:

```python
print("meow")
print("meow")
print("meow")
```
Running this code by typing `python cat.py`, you’ll notice that the program meows three times.

In developing as a programmer, you want to consider how one could improve areas of one’s code where one types the same thing over and over again. Imagine where one might want to “meow” 500 times. Would it be logical to type that same expression of `print("meow")` over and over again?
Loops enable you to create a block of code that executes over and over again.
### While
The `while` loop is nearly universal throughout all coding languages.
Such a loop will repeat a block of code over and over again.
In the text editor window, edit your code as follows:
```python
i = 3
while i != 0:
    print("meow")
```
Notice how even though this code will execute print("meow") multiple times, it will never stop! It will loop forever. while loops work by repeatedly asking if the condition of the loop has been fulfilled. In this case, the compiler is asking, “does i not equal zero?” When you get stuck in a loop that executes forever, you can press control-c on your keyboard to break out of the loop.

To fix this loop that lasts forever, we can edit our code as follows

```python
i = 3
while i != 0:
  print("meow")
  i = i - 1
```
Notice that now our code executes properly, reducing i by 1 for each “iteration” through the loop. The term iteration has special significance within coding. By iteration, we mean one cycle through the loop. The first iteration is the “0th” iteration through the loop. The second is the “1st” iteration. In programming, we count starting with 0, then 1, then 2.

We can further improve our code as follows:

  ```python
  i = 1
  while i <= 3:
      print("meow")
      i = i + 1
  ```
Notice that when we code `i = i + 1` we assign the value of `i` from the right to the left. Above, we are starting `i` at one, like most humans count (1, 2, 3). If you execute the code above, you’ll see it meows three times. It’s best practice in programming to begin counting with zero.

We can improve our code to start counting with zero:
```python
i = 0
while i < 3:
    print("meow")
    i += 1
```
Notice how changing the operator to `i < 3` allows our code to function as intended. We begin by counting with 0 and it iterates through our loop three times, producing three meows. Also, notice how `i += 1` is the same as saying `i = i + 1`.

Our code at this point is illustrated as follows:
<div class="mermaid" data-original-code="flowchart TD
  A([start]) --> B[i = 0]
  B --> C{i < 3}
  C -- True --> D[&quot;#quot;meow#quot;&quot;]
  D --> E[i += 1]
  E --> C
  C -- False --> F([stop])
" data-processed="true"><svg aria-roledescription="flowchart-v2" role="graphics-document document" viewBox="-8 -8 223.96875 480.984375" style="max-width: 223.96875px;" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" width="100%" id="mermaid-1738936063079"><style>#mermaid-1738936063079{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;fill:#ccc;}#mermaid-1738936063079 .error-icon{fill:#a44141;}#mermaid-1738936063079 .error-text{fill:#ddd;stroke:#ddd;}#mermaid-1738936063079 .edge-thickness-normal{stroke-width:2px;}#mermaid-1738936063079 .edge-thickness-thick{stroke-width:3.5px;}#mermaid-1738936063079 .edge-pattern-solid{stroke-dasharray:0;}#mermaid-1738936063079 .edge-pattern-dashed{stroke-dasharray:3;}#mermaid-1738936063079 .edge-pattern-dotted{stroke-dasharray:2;}#mermaid-1738936063079 .marker{fill:lightgrey;stroke:lightgrey;}#mermaid-1738936063079 .marker.cross{stroke:lightgrey;}#mermaid-1738936063079 svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:16px;}#mermaid-1738936063079 .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#ccc;}#mermaid-1738936063079 .cluster-label text{fill:#F9FFFE;}#mermaid-1738936063079 .cluster-label span,#mermaid-1738936063079 p{color:#F9FFFE;}#mermaid-1738936063079 .label text,#mermaid-1738936063079 span,#mermaid-1738936063079 p{fill:#ccc;color:#ccc;}#mermaid-1738936063079 .node rect,#mermaid-1738936063079 .node circle,#mermaid-1738936063079 .node ellipse,#mermaid-1738936063079 .node polygon,#mermaid-1738936063079 .node path{fill:#1f2020;stroke:#81B1DB;stroke-width:1px;}#mermaid-1738936063079 .flowchart-label text{text-anchor:middle;}#mermaid-1738936063079 .node .label{text-align:center;}#mermaid-1738936063079 .node.clickable{cursor:pointer;}#mermaid-1738936063079 .arrowheadPath{fill:lightgrey;}#mermaid-1738936063079 .edgePath .path{stroke:lightgrey;stroke-width:2.0px;}#mermaid-1738936063079 .flowchart-link{stroke:lightgrey;fill:none;}#mermaid-1738936063079 .edgeLabel{background-color:hsl(0, 0%, 34.4117647059%);text-align:center;}#mermaid-1738936063079 .edgeLabel rect{opacity:0.5;background-color:hsl(0, 0%, 34.4117647059%);fill:hsl(0, 0%, 34.4117647059%);}#mermaid-1738936063079 .labelBkg{background-color:rgba(87.75, 87.75, 87.75, 0.5);}#mermaid-1738936063079 .cluster rect{fill:hsl(180, 1.5873015873%, 28.3529411765%);stroke:rgba(255, 255, 255, 0.25);stroke-width:1px;}#mermaid-1738936063079 .cluster text{fill:#F9FFFE;}#mermaid-1738936063079 .cluster span,#mermaid-1738936063079 p{color:#F9FFFE;}#mermaid-1738936063079 div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(20, 1.5873015873%, 12.3529411765%);border:1px solid rgba(255, 255, 255, 0.25);border-radius:2px;pointer-events:none;z-index:100;}#mermaid-1738936063079 .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#ccc;}#mermaid-1738936063079 :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}</style><g><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="10" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointEnd"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 0 L 10 5 L 0 10 z"></path></marker><marker orient="auto" markerHeight="12" markerWidth="12" markerUnits="userSpaceOnUse" refY="5" refX="0" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-pointStart"><path style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 0 5 L 10 10 L 10 0 z"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="11" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleEnd"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5" refX="-1" viewBox="0 0 10 10" class="marker flowchart" id="flowchart-circleStart"><circle style="stroke-width: 1; stroke-dasharray: 1, 0;" class="arrowMarkerPath" r="5" cy="5" cx="5"></circle></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="12" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossEnd"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><marker orient="auto" markerHeight="11" markerWidth="11" markerUnits="userSpaceOnUse" refY="5.2" refX="-1" viewBox="0 0 11 11" class="marker cross flowchart" id="flowchart-crossStart"><path style="stroke-width: 2; stroke-dasharray: 1, 0;" class="arrowMarkerPath" d="M 1,1 l 9,9 M 10,1 l -9,9"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-A LE-B" id="L-A-B-0" d="M145.4296875,39L145.4296875,43.166666666666664C145.4296875,47.333333333333336,145.4296875,55.666666666666664,145.4296875,64C145.4296875,72.33333333333333,145.4296875,80.66666666666667,145.4296875,84.83333333333333L145.4296875,89"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-B LE-C" id="L-B-C-0" d="M145.4296875,128L145.4296875,132.16666666666666C145.4296875,136.33333333333334,145.4296875,144.66666666666666,145.51302083333334,153.08333333333334C145.59635416666666,161.5,145.76302083333334,170,145.84635416666666,174.25L145.9296875,178.5"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-C LE-D" id="L-C-D-0" d="M121.12447107025977,238.67915857025977L106.59461130854982,248.89669464188316C92.06475154683984,259.1142307135065,63.00503202341992,279.5493028567533,48.475172261709965,295.9335055950433C33.9453125,312.3177083333333,33.9453125,324.6510416666667,33.9453125,330.8177083333333L33.9453125,336.984375"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-D LE-E" id="L-D-E-0" d="M33.9453125,375.984375L33.9453125,380.1510416666667C33.9453125,384.3177083333333,33.9453125,392.6510416666667,43.916015625,401.91697881593717C53.88671875,411.18291596520766,73.828125,421.38145693041525,83.798828125,426.4807274130191L93.76953125,431.5799978956229"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-E LE-C" id="L-E-C-0" d="M148.14453125,431.5799978956229L158.115234375,426.4807274130191C168.0859375,421.38145693041525,188.02734375,411.18291596520766,197.998046875,398.66697881593717C207.96875,386.1510416666667,207.96875,371.3177083333333,207.96875,354.484375C207.96875,337.6510416666667,207.96875,318.8177083333333,200.74725939390814,300.1993551894252C193.5257687878163,281.58100204551704,179.08278757563258,263.1776290910341,171.86129696954072,253.97594261379263L164.63980636344886,244.77425613655114"></path><path marker-end="url(#flowchart-pointEnd)" style="fill:none;" class="edge-thickness-normal edge-pattern-solid flowchart-link LS-C LE-F" id="L-C-F-0" d="M145.9296875,263.484375L145.84635416666666,269.5677083333333C145.76302083333334,275.6510416666667,145.59635416666666,287.8177083333333,145.51302083333334,300.0677083333333C145.4296875,312.3177083333333,145.4296875,324.6510416666667,145.4296875,330.8177083333333L145.4296875,336.984375"></path></g><g class="edgeLabels"><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(33.9453125, 299.984375)" class="edgeLabel"><g transform="translate(-15.609375, -12)" class="label"><foreignObject height="24" width="31.21875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">True</span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g class="edgeLabel"><g transform="translate(0, 0)" class="label"><foreignObject height="0" width="0"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel"></span></div></foreignObject></g></g><g transform="translate(145.4296875, 299.984375)" class="edgeLabel"><g transform="translate(-18.3671875, -12)" class="label"><foreignObject height="24" width="36.734375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="edgeLabel">False</span></div></foreignObject></g></g></g><g class="nodes"><g transform="translate(145.4296875, 19.5)" id="flowchart-A-24" class="node default default flowchart-label"><rect height="39" width="58.546875" y="-19.5" x="-29.2734375" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-16.8984375, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="33.796875"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">start</span></div></foreignObject></g></g><g transform="translate(145.4296875, 108.5)" id="flowchart-B-25" class="node default default flowchart-label"><rect height="39" width="45.984375" y="-19.5" x="-22.9921875" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-15.4921875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="30.984375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">i = 0</span></div></foreignObject></g></g><g transform="translate(145.4296875, 220.4921875)" id="flowchart-C-27" class="node default default flowchart-label"><polygon style="" transform="translate(-42.4921875,42.4921875)" class="label-container" points="42.4921875,0 84.984375,-42.4921875 42.4921875,-84.984375 0,-42.4921875"></polygon><g transform="translate(-15.4921875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="30.984375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">i &lt; 3</span></div></foreignObject></g></g><g transform="translate(33.9453125, 356.484375)" id="flowchart-D-29" class="node default default flowchart-label"><rect height="39" width="67.890625" y="-19.5" x="-33.9453125" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-26.4453125, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="52.890625"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">"meow"</span></div></foreignObject></g></g><g transform="translate(120.95703125, 445.484375)" id="flowchart-E-31" class="node default default flowchart-label"><rect height="39" width="54.375" y="-19.5" x="-27.1875" ry="0" rx="0" style="" class="basic label-container"></rect><g transform="translate(-19.6875, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="39.375"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">i += 1</span></div></foreignObject></g></g><g transform="translate(145.4296875, 356.484375)" id="flowchart-F-35" class="node default flowchart-label"><rect height="39" width="55.078125" y="-19.5" x="-27.5390625" ry="19.5" rx="19.5" style=""></rect><g transform="translate(-15.1640625, -12)" style="" class="label"><rect></rect><foreignObject height="24" width="30.328125"><div style="display: inline-block; white-space: nowrap;" xmlns="http://www.w3.org/1999/xhtml"><span class="nodeLabel">stop</span></div></foreignObject></g></g></g></g></g></svg></div>

Notice how our loop counts i up to, but not through `3`.

### For
A `for` loop is a different type of loop.
To best understand a `for` loop, it’s best to begin by talking about a new variable type called a `list` in Python. As in other areas of our lives, we can have a grocery list, a to-do list, etc.
A `for` loop iterates through a `list` of items. For example, in the text editor window, modify your `cat.py` code as follows:
```python
for i in [0, 1, 2]:
    print("meow")
```
> Notice how clean this code is compared to your previous `while` loop code. In this code, i begins with 0, meows, i is assigned 1, meows, and, finally, i is assigned 2, meows, and then ends.

While this code accomplishes what we want, there are some possibilities for improving our code for extreme cases. At first glance, our code looks great. However, what if you wanted to iterate up to a million? It’s best to create code that can work with such extreme cases. Accordingly, we can improve our code as follows:
```python
for i in range(3):
    print("meow")
```
> Notice how `range(3)` provides back three values (0, 1, and 2) automatically. This code will execute and produce the intended effect, meowing three times.

Our code can be further improved. Notice how we never use i explicitly in our code. That is, while Python needs the i as a place to store the number of the iteration of the loop, we never use it for any other purpose. In Python, if such a variable does not have any other significance in our code, we can simply represent this variable as a single underscore `_`. Therefore, you can modify your code as follows:
```python
for _ in range(3):
    print("meow")
```
> Notice how changing the i to _ has zero impact on the functioning of our program.

Our code can be further improved. To stretch your mind to the possibilities within Python, consider the following code:
```python
print("meow" * 3)
```
> Notice how it will meow three times, but the program will produce meowmeowmeow as the result. Consider: How could you create a line break at the end of each meow?

Indeed, you can edit your code as follows:

```python
print("meow\n" * 3, end="")
```
> Notice how this code produces three meows, each on a separate line. By adding end="" and the \n we tell the compiler to add a line break at the end of each meow.

### Combining while and for, with user input

```python
while True:
    n = int(input("What's n? "))
    if n < 0:
        continue
    else:
        break
```
```python
while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("meow")
```
And prior learning, we can use functions to further improver our code:
```python
def main():
    meow(get_number())


def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n


def meow(n):
    for _ in range(n):
        print("meow")


main()
```


## Tuples, Lists, Dictionaries and Sets
### Tuple
A tuple is a group of one or multiple values that is considered as one.
It consists of a number of values separated by commas. Tuples are usually written with parentheses around them, but the parentheses are not necessary (except in situations where confusion would otherwise arise). An example:
```python
t1 = ("apple", "mango")
print(type(t1)) # <class 'tuple'>
t2 = "banana","cherry"
print(type(t2)) # <class 'tuple'>
```
In a tuple you can mix different data types:
```python
t1 = ("apple", 3, 1.4)
t2 = ("apple", 3, 1.4, ("banana", 5))
```
And us the `len()`-function to determine how many elements or inside the tuple.
```python
t1 = ("apple", "mango")
t2 = ("apple", 3, 1.4)
t3 = ("apple", 3, 1.4, ("banana", 5))
print( len( t1 ) ) #2
print( len( t2 ) ) #3
print( len( t3 ) ) #4
```
We might wonder why the length of `t3` is 4 and not 5. Note the last element of t3. This is also a tuple `("banana", 5)`

We can use the `max()` and `min()` functions to determine the maximum and minimum of a tuple consisting of numbers, respectively. We can add the elements of a tuple with numerical elements together using the sum() function.

```python
t1 = (327, 419, 101, 667, 925, 225)
print(max(t1))
print(min(t1))
print(sum(t1))
```

We can test if an element is part of a tuple using the in operator.

```python
t1 = ("apple", "banana", "cherry")
print("banana" in t1)
print("mango" in t1)
```

Just like with strings, you can access individual elements of a tuple via indices. Where the individual elements of strings are characters, in tuples they are values. For example:
```python
t1 = ("apple", "banana", "cherry", "durian")
print(t1[2])
```
You can even create sub-tuples, with the same rules as you have for substrings. A sub-tuple is also a tuple. For example:
```python
t1 = ("apple", "banana", "cherry", "durian", "mango")
print(t1[1:4])
```
You can `compare` two tuples using the regular comparison operators. 
These operators first compare the first elements of both tuples. 
If they are different, the comparison of those two elements based on the rules for their data types gives the requested outcome. 
If they are the same, the next elements of both tuples are compared, and so on.

```python
t1 = ("apple", "banana")
t2 = ("apple", "banana")
t3 = ("apple", "cherry")
t4 = ("apple", "banana", "cherry")
print(t1 == t2) #True
print(t1 < t3) #True
print(t1 > t4) #False
print(t3 > t4)  #False
```
But most important!
Just like strings, tuples are **immutable**. This means we cannot assign a new value to an element of a tuple. The example below causes a runtime error if we execute it.
```python
t1 = ("apple", "banana", "cherry", "durian")
t1[0] = "mango"  # Runtime error
```
### List
Consider the world of Hogwarts from the famed Harry Potter universe.
In the terminal, type `code hogwarts.py`.
In the text editor, code as follows:
```python
students = ["Hermione", "Harry", "Ron"]

print(students[0])
print(students[1])
print(students[2])
```
> Notice how we have a list of students with their names as above. We then print the student who is at the 0th location, “Hermione”. Each of the other students is printed as well.

Just as we illustrated previously, we can use a loop to iterate over the list. You can improve your code as follows:
```python
students = ["Hermione", "Harry", "Ron"]

for student in students:
    print(student)
```
> Notice that for each student in the students list, it will print the student as intended. You might wonder why we did not use the _ designation as discussed prior. We choose not to do this because student is explicitly used in our code.

You can learn more in Python’s documentation of [lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists).

We can utilize `len` as a way of checking the length of the list called students, as seen in tuple.

### Dictionary
`dict`s or dictionaries is a data structure that allows you to associate keys with values.
Where a `list` is a list of multiple values, a `dict` associates a key with a value.
Considering the houses of Hogwarts, we might assign specific students to specific houses.

We could use lists alone to accomplish this:
| Student  | House      |
|----------|------------|
| Hermione | Gryffindor |
| Harry    | Gryffindor |
| Ron      | Griffindor |
| Draco    | Slytherin  |

```python
students = ["Hermione", "Harry", "Ron", "Draco"]
houses = ["Gryffindor", "Gryffindor", "Griffindor", "Slytherin"]
```
> Notice that we can promise that we will always keep these lists in order. The individual at the first position of students is associated with the house at the first position of the houses list, and so on. However, this can become quite cumbersome as our lists grow!

We can better our code using a `dict` as follows:
```python
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}
print(students["Hermione"])
print(students["Harry"])
print(students["Ron"])
print(students["Draco"])
```
Notice how we use `{}` curly braces to create a dictionary. Where `list`s use numbers to iterate through the list, `dict`s allow us to use words.

Run your code and make sure your output is as follows:
```bash
$ python hogwarts.py
Gryffindor
Gryffindor
Gryffindor
Slytherin
```
We can improve our code as follows:

```python
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}
for student in students:
    print(student)
```
> Notice how, executing this code, the for loop will only iterate through all the keys, resulting in a list of the names of the students. How could we print out both values and keys?

Modify your code as follows:

students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}
for student in students:
    print(student, students[student])
Notice how students[student] will go to each student’s key and find the value of their house. Execute your code, and you’ll notice how the output is a bit messy.

We can clean up the print function by improving our code as follows:

```python
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}
for student in students:
    print(student, students[student], sep=", ")
```
> Notice how this creates a clean separation of a , between each item printed.

If you execute `python hogwarts.py`, you should see the following:

```bash
$ python hogwarts.py
Hermione, Gryffindor
Harry, Gryffindor
Ron, Gryffindor
Draco, Slytherin
```
What if we have more information about our students? How could we associate more data with each of the students?

| name     | house      | patronus             |
|:---------|:-----------|:---------------------|
| Hermione | Gryffindor | Otter                |
| Harry    | Gryffindor | Stag                 |
| Ron      | Gryffindor | Jack Russell terrier |
| Draco    | Slytherin  |                      |

You can imagine wanting to have lots of data associated with multiple keys. Enhance your code as follows:
```python
students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]
```
> Notice how this code creates a list of dicts. The list called students has four dicts within it: One for each student. Also, notice that Python has a special None designation where there is no value associated with a key.

Now, you have access to a whole host of interesting data about these students. Now, further modify your code as follows:
```python
students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")
```
> Notice how the for loop will iterate through each of the dicts inside the list called students.

You can learn more in Python’s Documentation of [dicts](https://docs.python.org/3/tutorial/datastructures.html#dictionaries).
### Set
Sets are unordered data structures that can only contain unique elements. Few programming languages support the use of sets, but Python does. Sets are not often used, but they can sometimes provide a nice solution to a problem. You cannot access specific elements of a set via an index or a key. The only way to access elements of a set is through a for loop, or by using the in operator to test if an element exists in the set.
Python uses dictionaries to implement sets; specifically, it implements the elements of a set as keys of a dictionary. This means that only immutable data types can be stored in a set. However, sets themselves are mutable.
So maybe you think it's possible to create a empty set by assigning `{}` to a variable. This will create an empty dictionary and not an empty set. 
Instead, you create an empty set by assigning the return value of the `set()` function (without arguments) to a variable. 
```python
empty_set = set()
```
To create a set that already contains a few elements, you can assign those elements between curly braces to a variable. Alternatively, you can call the set() function with a list of elements as an argument.
```python
fruitset = {"apple", "banana", "cherry"}
print(fruitset)
```
Using the len() function, you can determine the number of elements in the set. You can use a for loop to iterate through a set. The variable in the for loop gets access to all elements of the set. There is no way to determine the order in which you will see the elements. You cannot sort them while they are in the set. However, you can cast the set to a list and then sort that list.
```python
fruitset = {"apple", "banana", "cherry", "durian", "mango"}
for element in fruitset:
    print(element)
print()
fruitlist = list(fruitset)
fruitlist.sort()
for element in fruitlist:
    print(element)
```
In dictionaries, we've seen that when you iterate through the elements of a dictionary, the order in which you encounter them is the order in which they were added to the dictionary (since Python 3.7). Because sets are essentially dictionaries with only keys, you might expect the same to be true for sets, but it is not. The order of elements in sets is unpredictable.
#### Methods
Below you'll see each method that we can use on a Set.
- **add() and update()**
  - To add a new element to a set, use the `add()` method with the new element as an argument. If you want to add multiple new elements, you can use the `update()` method with a list containing the new elements as an argument. You can also use a tuple or even a string as an argument. If you use a string, each character of the string is considered an element. Since a set can only contain unique elements, duplicates are ignored by these methods.
  - **Example**:
    ```python
    fruitset = {"apple", "banana", "cherry", "durian", "mango"}
    print(fruitset)
    fruitset.add("apple")
    fruitset.add("currant")
    print(fruitset)
    fruitset.update(["apple", "strawberry", "mango"])
    print(fruitset)
    ```
  - **Explanation**: The `add()` method adds a single element to the set, while the `update()` method can add multiple elements from a list, tuple, or string. Duplicates are ignored.

- **remove(), discard(), and clear()**
  - To remove elements from a set, use the `remove()` or `discard()` methods. Both take the element to be removed as an argument. The difference is that `remove()` raises a runtime error if the element does not exist in the set, while `discard()` ignores non-existent elements. The `clear()` method removes all elements from the set at once.
  - **Example**:
    ```python
    fruitset = {"apple", "banana", "cherry", "durian", "mango"}
    print(fruitset)
    fruitset.remove("apple")
    print(fruitset)
    fruitset.clear()
    print(fruitset)
    ```
  - **Explanation**: The `remove()` method deletes a specified element and raises an error if the element is not found. The `discard()` method also deletes a specified element but does not raise an error if the element is not found. The `clear()` method removes all elements from the set.

- **pop()**
  - The `pop()` method removes an element from the set and returns it. You cannot specify which element to remove, and you cannot predict which element it will be, because sets are unordered.
  - **Example**:
    ```python
    fruitset = {"apple", "banana", "cherry", "durian", "mango"}
    while len(fruitset) > 0:
        print(fruitset.pop())
    ```
  - **Explanation**: The `pop()` method removes and returns an arbitrary element from the set. The order of elements in a set is unpredictable.

- **copy()**
  - Just like with lists and dictionaries, if you assign an existing set to another variable, you create an alias. If you want to create a copy of the set, you can use the `copy()` method.
  - **Example**:
    ```python
    fruitset = {"apple", "banana", "cherry"}
    fruitset_copy = fruitset.copy()
    print(fruitset_copy)
    ```
  - **Explanation**: The `copy()` method creates a shallow copy of the set, allowing you to modify the copy without affecting the original set.

- **union()**
  - The union of two sets is a set that contains all elements from both sets. You can use the `union()` method on one set with the other set as an argument to get the union of both. This does not change the original sets. Alternatively, you can use the `|` operator to create the union.
  - **Example**:
    ```python
    fruit1 = {"apple", "banana", "cherry"}
    fruit2 = {"banana", "cherry", "durian"}
    fruitunion = fruit1.union(fruit2)
    print(fruitunion)
    fruitunion = fruit1 | fruit2
    print(fruitunion)
    ```
  - **Explanation**: The `union()` method and the `|` operator combine all unique elements from both sets into a new set.

- **intersection()**
  - The intersection of two sets is a set that contains only the elements that both sets have in common. You can use the `intersection()` method on one set with the other set as an argument to get the intersection of both. This does not change the original sets. Alternatively, you can use the `&` operator to create the intersection.
  - **Example**:
    ```python
    fruit1 = {"apple", "banana", "cherry"}
    fruit2 = {"banana", "cherry", "durian"}
    fruitintersection = fruit1.intersection(fruit2)
    print(fruitintersection)
    fruitintersection = fruit1 & fruit2
    print(fruitintersection)
    ```
  - **Explanation**: The `intersection()` method and the `&` operator create a new set with elements that are common to both sets.

- **difference()**
  - The difference of two sets is a set that contains the elements of the first set, with the elements that the first set has in common with the second set removed. You can create the difference by calling the `difference()` method on one set with the other set as an argument. Elements that are in the second set but not in the first set are ignored. This does not change the original sets. Alternatively, you can use the `-` operator to create the difference.
  - **Example**:
    ```python
    fruit1 = {"apple", "banana", "cherry"}
    fruit2 = {"banana", "cherry", "durian"}
    fruitdifference = fruit1.difference(fruit2)
    print(fruitdifference)
    fruitdifference = fruit1 - fruit2
    print(fruitdifference)
    fruitdifference = fruit2 - fruit1
    print(fruitdifference)
    ```
  - **Explanation**: The `difference()` method and the `-` operator create a new set with elements that are in the first set but not in the second set.

- **isdisjoint(), issubset(), and issuperset()**
  - The methods `isdisjoint()`, `issubset()`, and `issuperset()` are all called on a set with a second set as an argument. They all return `True` or `False`. `isdisjoint()` returns `True` if the two sets have no elements in common. `issubset()` returns `True` if all elements of the first set are also in the set that serves as the argument. `issuperset()` returns `True` if all elements of the set that serves as the argument are also in the first set.
  - **Example**:
    ```python
    fruit1 = {"apple", "banana", "cherry"}
    fruit2 = {"banana", "cherry"}
    print(fruit1.isdisjoint(fruit2))
    print(fruit1.issubset(fruit2))
    print(fruit2.issubset(fruit1))
    print(fruit1.issubset(fruit1))
    print(fruit1.issuperset(fruit2))
    print(fruit2.issuperset(fruit1))
    print(fruit1.issuperset(fruit1))
    ```
  - **Explanation**: The `isdisjoint()` method checks if two sets have no elements in common. The `issubset()` method checks if one set is a subset of another. The `issuperset()` method checks if one set is a superset of another.
## Exceptions
Exceptions are things that go wrong within our coding.
In our text editor, type `code hello.py` to create a new file. Type as follows (with the intentional errors included):

```python
print("hello, world)
```
> Notice that we intentionally left out a quotation mark.

Running `python hello.py` in our terminal window, an error is outputted. The compiler states that it is a “syntax error.”” Syntax errors are those that require you to double-check that you typed in your code correction.

You can learn more in Python’s documentation of [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html).

### Runtime Errors
Runtime errors refer to those created by unexpected behavior within your code. For example, perhaps you intended for a user to input a number, but they input a character instead. Your program may throw an error because of this unexpected input from the user.
In your terminal window, run `code number.py`. Code as follows in your text editor:
```python
x = int(input("What's x? "))
print(f"x is {x}")
```
> Notice that by including the `f`, we tell Python to interpolate what is in the curly braces as the value of `x`. Further, testing out your code, you can imagine how one could easily type in a string or a character instead of a number. Even still, a user could type nothing at all – simply hitting the enter key.

As programmers, we should be defensive to ensure that our users are entering what we expected. We might consider “corner cases” such as `-1, 0, or cat`.

If we run this program and type in “cat”, we’ll suddenly see `ValueError: invalid literal for int() with base 10: 'cat'` Essentially, the Python interpreter does not like that we passed “cat” to the `int` function.

An effective strategy to fix this potential error would be to create “error handling” to ensure the user behaves as we intend.

### try

In Python `try` and `except` are ways of testing out user input before something goes wrong. Modify your code as follows:
```python
try:
    x = int(input("What's x?"))
    print(f"x is {x}")
except ValueError:
    print("x is not an integer")
```
> Notice how, running this code, inputting `50` will be accepted. However, typing in `cat` will produce an error visible to the user, instructing them why their input was not accepted.

This is still not the best way to implement this code. Notice that we are trying to do two lines of code. For best practice, we should only try the fewest lines of code possible that we are concerned could fail. Adjust your code as follows:
```python
try:
    x = int(input("What's x?"))
except ValueError:
    print("x is not an integer")

print(f"x is {x}")
```
Notice that while this accomplishes our goal of trying as few lines as possible, we now face a new error! We face a `NameError` where `x is not defined`. Look at this code and consider: Why is x not defined in some cases?

Indeed, if you examine the order of operations in `x = int(input("What's x?"))`, working right to left, it could take an incorrectly inputted character and attempt to assign it as an integer. If this fails, the assignment of the value of `x` never occurs. Therefore, there is no x to print on our final line of code.

### else
It turns out that there is another way to implement `try` that could catch errors of this nature.

Adjust your code as follows:
```python
try:
    x = int(input("What's x?"))
except ValueError:
    print("x is not an integer")
else:
    print(f"x is {x}")
```
> Notice that if no exception occurs, it will then run the block of code within `else`. Running `python number.py` and supplying `50`, you’ll notice that the result will be printed. Trying again, this time supplying `cat`, you’ll notice that the program now catches the error.

Considering improving our code, notice that we are being a bit rude to our user. If our user does not cooperate, we currently simply end our program. Consider how we can use a loop to prompt the user for `x` and if they don’t prompt again! Improve your code as follows:
```python
while True:
    try:
        x = int(input("What's x?"))
    except ValueError:
        print("x is not an integer")
    else:
        break

print(f"x is {x}")
```
> Notice that `while True` will loop forever. If the user succeeds in supplying the correct input, we can break from the loop and then print the output. Now, a user that inputs something incorrectly will be asked for input again.

Remember we try to write a function for each functionality. Let's do this and add a new statement.

### pass
We can make it such that our code does not warn our user, but simply re-asks them our prompting question by modifying our code as follows:
```python
def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
    while True:
        try:
            return int(input("What's x?"))
        except ValueError:
            pass


main()
```
Notice that our code will still function but will not repeatedly inform the user of their error. In some cases, you’ll want to be very clear to the user what error is being produced. Other times, you might decide that you simply want to ask them for input again.

One final refinement that could improve the implementation of this `get_int` function. Right now, notice that we are relying currently upon the honor system that the `x` is in both the `main` and `get_int` functions. We probably want to pass in a prompt that the user sees when asked for input. Modify your code as follows.

```python
def main():
    x = get_int("What's x? ")
    print(f"x is {x}")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass


main()
```
You can learn more in Python’s documentation of [pass](https://docs.python.org/3/tutorial/controlflow.html#pass-statements).

