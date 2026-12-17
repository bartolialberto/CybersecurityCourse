# MITRE ATT&CK NAVIGATOR. 

We will use the [hosted webapp](https://mitre-attack.github.io/attack-navigator/). The webapp sources are public domain. The webapp could be hosted locally, which may be useful if one did not want to disclose any analysis to anyone.

We will assess the defensive usage of multi-factor authentication (MFA) against two recent and highly relevant campaigns:
 
- CUBA ransomware campaign: [CISA alert](https://www.cisa.gov/uscert/ncas/alerts/aa22-335a)
- HIVE ransomware campaign: [CISA alert](https://www.cisa.gov/uscert/ncas/alerts/aa22-321a)

The `help` button of NAVIGATOR seems quite useful.

## Demo and report

In the lectures I pointed out that some "analysis" of "some manually constructed layers" may be enough for the demo and report required for the exam. Such a simple demo is very unlikely to be assigned a grade increment.

Idea for a more complex activity (which would likely receive a significant grade increment): development of a tool that:

1. Takes a technical report or blog post as input (perhaps its URL);
2. Extracts the mentioned ATT&CK techniques (for example by means of a regular expression that matches technique identifiers)
3. Construct a Navigator layer that summarizes the corresponding report (layers are internally represented in `json`);

Automated activities of this kind, with a much higher level of scale and complexity, are often used by specialized companies. 

## Layers

A _layer_ is a set of _annotated_ techniques, where an annotation can consist of one or more of: background color; textual description, possibly including an URL; numerical score and more.

Such a set may describe the techniques relevant for a specific attack campaign, for a specific software, for a specific data source, for a specific mitigation, as well as any combination of them.

One can instruct the NAVIGATOR webapp to:

- start from an empty layer;
- load a layer from a file or from an URL;
- construct a layer by combining the numerical scores assigned to techniques of other layers already loaded in the webapp.
- select all the techniques relevant to a specific category of the ATT&CK framework (threat group, software, mitigation and alike; _magnifying glass_ button in the "selection controls" section).

![img.png](navigator_menu.png)

After working on a layer, one can save the resulting layer in a file for later usage or distribution.

Each technique is linked to the corresponding page of the MITRE ATT&CK framework, that describes the technique along with detections, mitigations and alike. The link can be found in the menu that appears by clicking the right button on the technique.

### Understanding background colors

Background colors can be assigned to techniques in two ways:

1. Individually, to each mouse-selected(s) technique (_color_ button in the "technique controls" section).
2. Globally, based on the _numerical score_ possibly assigned to a technique (_gradient color_ button in the "layer controls" section).

The gradient color button allows selecting:

- a minimum and maximum score values;
- a number of intervals;
- a color for each interval;

This way, one can grasp quickly how scores are distributed across techniques.

_Criterion 1 takes priority over criterion 2_: if a background color has been chosen for a technique, then the gradient color based on the score will _not_ be applied to that technique.

## Lab

### Load existing layers

To save time, the layers required for this activity have been prepared already and can be uploaded in the webapp.

- Create new layer from existing CUBA layer ([CUBA json](cubav14.json))
- Create new layer from existing HIVE layer ([HIVE json](hivev14.json))
- Create new layer from existing MFA layer ([MFA json](mfav14.json))

_UPDATE March 2025_: These layers were created with version 14 of the framework, while the current version of the framework is 16; on loading, you will be asked whether you want to use version 14 or automatically convert to version 16; in the latter case, you will be asked to review several screens before you can use the layer, so you may want to use version 14. If anyone converts these layers to version 16, please send them to me so I can put them on this page for everyone to use :)

Each layer consists of a set of techniques annotated with a background color and without any score.

After loading a layer, click on the "expand annotated sub-techniques" button in the layer controls section. You will see that some layers use sub-techniques that would not be visible without such an expansion 

### Define scores for each layer 

In each layer, assign a score to each technique selected in that layer. This can be done with the score button in the “technique controls” section. You may want to select multiple techniques (mouse+shift) and then assign the same score to all the selected techniques.

In general, one could assign different scores to different techniques. In this exercise we will assign the same score to all the selected techniques in a given layer:

- CUBA 5
- HIVE 5
- MFA 20

Note that numerical scores are not immediately visible: to see the score of a specific technique, one has to select that technique with the mouse and the click on the score button in the "technique controls" section.

### Create new layer from the three existing layers 

Create a new tab (press +).

![df5c38bd8cce8e8c087c218024d6318a.png](../_resources/df5c38bd8cce8e8c087c218024d6318a-1.png)

Then select “create layer from other layers” and in the “score expression” field define a sum of the three previously loaded layers (probably it will be “a + b + c” and probably you will need to insert a space in between operands and operators).

_Do not insert anything in the other fields_ (in particular, do not define any gradient or coloring at this stage).

![26e0df2a7b4f4d5b6813ded9be0b4490.png](../_resources/26e0df2a7b4f4d5b6813ded9be0b4490-1.png)

At this point you will have a new layer in which each technique will be automatically given a score that is the sum of the score of the three other layers.

With the values suggested in the previous section there will be these possible scores:

- 5 Technique used by one attack campaign and not mitigated by MFA
- 10 Technique used by both attack campaigns and not mitigated by MFA
- 20 Technique not used by any of the attack campaigns and mitigated by MFA
- 25 Technique used by one attack campaign and mitigated by MFA
- 30 Technique used by both attack campaign and mitigated by MFA

### Define a gradient color in the newly created layer 

Define a gradient color criterion that allows understanding the scores of interest quickly :

- 5 or 10:	used in the attack campaigns but uncovered by MFA
- 20:		covered by MFA but not used in the attack campaigns
- 25 or 30:	used in the attack campaigns and covered by MFA

Save layer for later use (buttons in “layer controls” section; excel or json, the latter can be loaded in the tool later).

## ANALYZE RESULTS 

You will see that MFA does provide some mitigation against several of the techniques used in the considered attack campaigns but not all.

1. Consider the uncovered technique in “Command and Control”.
2. Locate that technique in [https://attack.mitre.org/matrices/enterprise/](https://attack.mitre.org/matrices/enterprise/).
3. Read the suggested detections and mitigations carefully.
4. For each of them
    1. Do you know it?
    2. Is it implemented in our environment?
    3. If yes, to which degree?
1. Consider the uncovered technique in “Privilege Escalation”.
2. Repeat the above analysis.


### Further activities, if you want…



1. Create and save  a layer for describing the Uber breach (shown in the slides).
2. Analyze effectiveness of MFA for this specific breach.
3. Analyze effectiveness of MFA for this breach, CUBA and HIVE together.
