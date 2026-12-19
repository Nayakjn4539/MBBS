---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 278
---

# Upper GI bleeding

### Clinical Markers
Upper gastrointestinal (GI) bleeding in children typically presents with two primary clinical markers:
*   **Haematemesis**: Vomiting of blood, which is a direct marker of an upper GI bleeding lesion.
*   **[[Melaena]]**: The passage of dark, tarry stools stained with blood pigments or altered blood. While it usually signifies lower GI bleeding, a colonic lesion should only be considered after excluding an upper GI source.

### Causes of Upper GI Bleeding
The etiology of upper GI bleeding varies depending on the age of the child:

#### Neonates
*   **Swallowed maternal blood**: Blood ingested during delivery or from cracked maternal nipples during breastfeeding.
*   **Haemorrhagic disease of the newborn**: Due to vitamin K deficiency.

#### Infants and Older Children
*   **[[Oesophageal Ulcers and Varicosities#Oesophageal Varices|Oesophageal varices]]**: Often secondary to [[portal hypertension]]. Bleeding can be sudden, profuse, and life-threatening.
*   **Gastric and duodenal ulcers**: [[Peptic ulcer disease]] may present with epigastric pain, recurrent haemorrhage, or vomiting. 
*   **Secondary Ulcers**: Such as **Curling's ulcers**, which are associated with severe infections or extensive burns.
*   **Mallory-Weiss tear**: A tear in the mucosal layer at the junction of the esophagus and stomach, often following forceful retching or vomiting.
*   **Drugs**: Use of **Non-steroidal anti-inflammatory drugs (NSAIDs)**.
*   **Vascular malformations**.

### Diagnostic Approach
The diagnostic sequence is guided by the presentation and suspected etiology:
*   **Upper GI endoscopy**: This is the primary diagnostic and often therapeutic tool for a child presenting with haematemesis. During endoscopy, biopsies of the pyloric antrum and duodenal mucosa can be taken to establish the presence of **[[Helicobacter pylori]]** (which typically presents as nodular gastritis).
*   **Apt test (Alkali denaturation test)**: In a well neonate presenting with fresh bleeding from the GI tract, it is crucial to differentiate swallowed maternal blood from neonatal blood. 
    *   *Procedure*: The bloody vomitus or stool is mixed with five parts of sterile water, centrifuged, and 0.25% sodium hydroxide is added.
    *   *Interpretation*: Maternal adult hemoglobin (**HbA**) changes from pink to yellow-brown, whereas fetal hemoglobin (**HbF**) remains pink.
*   **Urea breath test**: A reliable, non-invasive test used for the detection of *H. pylori* infection.

> [!warning] Diagram Alert
> Algorithm for the evaluation and differential diagnosis of upper GI bleeding in children, including the use of endoscopy and the Apt test in neonates

### Management Principles
The management of massive GI haemorrhage is primarily aimed at:
1.  **Resuscitation**: Rapid and adequate fluid and blood transfusion to maintain circulating volume.
2.  **Localization**: Identifying the site of bleeding via endoscopy.
3.  **Definitive Treatment**: Executing a plan to stop the haemorrhage.

#### Management of Specific Conditions

**1. Oesophageal Varices**
Bleeding from varices can cause rapid exsanguination and requires aggressive intervention:
*   **Medical therapy**: Intravenous infusions of **[[Antidiuretic Hormone|vasopressin]]** or **[[somatostatin]]** can help control bleeding.
*   **Endoscopic interventions**: Emergency endoscopy with injection of varices using **sclerosant agents** (sclerotherapy).
*   **Mechanical tamponade**: A **Sengstaken tube** can be used to tamponade oesophageal and gastric varices. The oesophageal balloon is inflated to 40 mmHg. Pressure must be intermittently released to prevent pressure necrosis. This is a temporary resuscitative measure prior to definitive treatment.
*   **Surgical shunting**: Emergency portocaval or splenorenal shunting is rarely necessary, as most patients can be managed with repeated sclerotherapy to allow collateral drainage to develop.

**2. Peptic Ulcer Disease**
*   **Eradication Therapy**: If *H. pylori* is present, a one-week triple therapy regimen is initiated, comprising **[[omeprazole]]**, **[[amoxicillin]]**, and either **[[clarithromycin]]** or **[[metronidazole]]**.
*   **Antisecretory Treatment**: The use of a **proton pump inhibitor** or **H2-receptor antagonist** is standard, though usually not needed beyond eradication unless complicated by severe haemorrhage or perforation.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
