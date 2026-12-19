---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 264
---

# Acute Pancreatitis

### Acute Pancreatitis in Children

Acute pancreatitis is an inflammatory process of the [[pancreas]] that presents as an acute abdominal emergency. In the pediatric population, the clinical signs and symptoms are often less dramatic compared to adults, and the condition may manifest as single, self-limited attacks or recurrent episodes. 

#### Etiology
The etiology of acute pancreatitis in children is broad and differs significantly from adults. Major causative factors include:

| Category | Specific Causes |
| :--- | :--- |
| **Trauma** | Accidental or non-accidental blunt [[Chest and Abdominal Trauma#Abdominal Trauma\|abdominal trauma]] |
| **Structural disease** | Choledochal cysts or anomalous pancreaticobiliary junctions leading to poor drainage and recurrent attacks |
| **Systemic diseases** | Various underlying systemic illnesses and connective tissue disorders |
| **Infections** | A wide variety of systemic infectious agents |
| **Drugs and [[Streptococcus pyogenes#Toxins\|Toxins]]** | Chemotherapeutic agents like [[L-asparaginase]], which can specifically induce severe hemorrhagic pancreatitis |

***Mnemonic to remember causes:*** **D-A-R-T-S**
*   **D**rugs/Toxins
*   **A**nomalies (Structural)
*   **R**heumatologic/Connective Tissue Disorders
*   **T**rauma
*   **S**ystemic/Infections

#### Clinical Features
The presentation of acute pancreatitis relies heavily on gastrointestinal symptoms:
*   **Abdominal pain**: The most consistent and prominent sign. The pain and localized abdominal tenderness are usually most marked in the upper abdomen.
*   **[[Vomiting]]**: Consistently accompanies the abdominal pain. 
*   *Note*: The disease can occasionally present as a complication or mimic other acute conditions, such as [[diabetic ketoacidosis]].

#### Diagnosis
There is a lack of a single "gold standard" diagnostic test for acute pancreatitis in children. The diagnosis is established through a combination of clinical evaluation, biochemical markers, and imaging.

*   **Biochemical Markers**:
    *   Total serum amylase and serum lipase are the primary enzymes measured.
    *   Considerable diagnostic importance is placed on the elevation of these enzymes, although their specificity and sensitivity in the pediatric age group can sometimes be unsatisfactory.
*   **Radiological Imaging**:
    *   **[[Ultrasonography]]**: This is the most commonly used preliminary test for evaluating children with abdominal pain when [[Acute Pancreatitis|pancreatitis]] is suspected.
    *   **Abdominal CT scan**: The use of computed tomography is generally reserved for cases where the ultrasound examination is technically unsatisfactory or fails to provide a conclusive picture.

> [!warning] Diagram Alert
> Diagnostic flowchart for pediatric acute pancreatitis detailing the step-wise approach from clinical suspicion, to serum enzyme assays (amylase/lipase), followed by first-line imaging (ultrasound) and secondary imaging (CT scan)

#### Management
Most specific therapeutic interventions for pancreatitis are of unproven benefit, making the cornerstone of therapy largely supportive and symptom-directed. 

*   **Supportive Care**: Directed at managing the symptoms of the pancreatic disease and preventing secondary complications.
*   **Nutritional and Fluid Support**: Provision of parenteral fluids and parenteral nutrition is crucial, especially when the child is kept nil per os (NPO) to rest the bowel.
*   **[[Anaesthesia and Pain Relief#Pain Management|Pain Management]]**: Adequate and aggressive administration of [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] to control severe abdominal pain.
*   **Antimicrobial Therapy**: Intravenous antibiotics are indicated in severe necrotizing or hemorrhagic pancreatitis (such as those induced by L-asparaginase) to prevent or treat secondary bacterial infections.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
