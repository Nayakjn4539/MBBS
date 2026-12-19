---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 254
---

# Gastro-oesophageal reflux Disease

### **Gastro-oesophageal Reflux Disease (GORD)**

Gastro-oesophageal reflux (GOR) is a physiological occurrence common during infancy, characterized by the effortless regurgitation of gastric contents into the oesophagus. It usually resolves spontaneously between 6 and 12 months of age as the infant spends more time upright, solid foods are introduced, and the anti-reflux mechanisms mature. 

When the reflux of gastric acid becomes pathologically frequent or severe, leading to mucosal damage, distressing symptoms, or complications, it is classified as gastro-oesophageal reflux disease (GORD).

---

### **Pathophysiology and Risk Factors**
The primary mechanism involves transient relaxations or incompetence of the lower oesophageal sphincter. GORD is more frequently observed and often more severe in children with specific underlying conditions:
*   [[Cerebral palsy]] and severe neurological deficits (associated with hypotonia and ineffective cough).
*   Bronchopulmonary dysplasia.
*   [[Cystic fibrosis]].
*   Cow's milk protein allergy or milk intolerance.
*   Hiatus hernia.
*   Psychomotor retardation.

> [!warning] Diagram Alert
> flowchart showing the pathophysiology of gastro-oesophageal reflux disease and its progression to systemic complications

---

### **Clinical Features**

Clinical manifestations vary significantly depending on the age of the child and the severity of the reflux. 

**In Infants:**
*   Recurrent, effortless, non-bilious vomiting or "posseting" (often worse after feeds or when the baby is moved/carried).
*   Irritability and excessive crying (especially during or after feeds).
*   Refusal to feed and subsequent [[failure to thrive]] or poor weight gain.
*   **Sandifer syndrome**: A specific presentation characterized by abnormal posturing, including tilting of the head to one side, arching of the back, and bizarre contortions of the trunk, often mimicking seizures.

**In Older Children:**
*   Heartburn, regurgitation, and epigastric pain.
*   Chronic respiratory symptoms (e.g., chronic cough, wheeze, hoarseness).
*   Dysphagia or feeding difficulties.

---

### **Complications**

If left untreated, severe GORD can lead to several local and systemic complications:
*   **Gastrointestinal:** Oesophagitis, oesophageal ulceration, and oesophageal stricture.
*   **Respiratory:** [[Aspiration pneumonia]], exacerbation of [[bronchial asthma]], recurrent wheeze, and life-threatening apnoea or laryngospasm in infants (presenting as Apparent Life-Threatening Events).

> **Mnemonic for GORD Complications: A SAD COW**
> *   **A** - Aspiration pneumonia / Apnoea
> *   **S** - Stricture
> *   **A** - [[Asthma]] exacerbation
> *   **D** - [[Dysphagia]]
> *   **C** - Cough (chronic)
> *   **O** - Oesophagitis
> *   **W** - Weight loss / Failure to thrive

---

### **Diagnostic Investigations**

Most infants with uncomplicated symptoms require no diagnostic testing, only parental reassurance. If symptoms are severe, atypical, or unresponsive to conservative measures, investigations are warranted:

1.  **24-hour oesophageal pH monitoring or Impedance study**: 
    *   Considered the gold standard for confirming the severity of acid reflux.
    *   Measures how often and for how long stomach acid (pH < 4) enters the oesophageal lumen.
    *   *Note:* Acid-blocking medications ([[proton pump inhibitors]], [[H2 receptor antagonists]]) must be discontinued before the procedure.
2.  **Barium swallow and meal**: 
    *   Highly sensitive for detecting reflux but has low specificity (as normal infants also exhibit reflux during the test). 
    *   Primarily useful for identifying anatomical abnormalities like hiatus hernia, oesophageal stricture, [[Achalasia Cardia|achalasia]], or swallowing incoordination.
3.  **Upper gastrointestinal endoscopy and Biopsy**: 
    *   Indicated to confirm the presence of oesophagitis and stricture formation.
    *   Crucial for ruling out eosinophilic oesophagitis (associated with allergies), which may not present with significant acid reflux on pH studies.

#### **Table: Differentiating Physiological GOR vs. Pathological GORD**

| Feature | Physiological GOR | Pathological GORD |
| :--- | :--- | :--- |
| **Growth/Weight** | Thriving, normal weight gain | Failure to thrive, weight loss |
| **Symptoms** | Painless, effortless posseting | Irritability, crying, pain, feed refusal |
| **Complications** | None | Oesophagitis, apnoea, aspiration |
| **Resolution** | Spontaneous by 12-18 months | May persist, requires medical/surgical intervention |

---

### **Management and Treatment**

The management of GORD follows a stepwise approach, starting with conservative measures and escalating to medical or surgical interventions for refractory cases.

**1. Conservative and Lifestyle Measures:**
*   **Reassurance:** The mainstay of treatment for simple, uncomplicated reflux.
*   **Dietary Modifications:** Trial of smaller, more frequent milk volumes. 
*   **Feed Thickeners:** Use of pre-thickened formula feeds or thickeners (e.g., Carobel) to reduce regurgitation. 
*   **Positioning:** Elevating the infant's head after feeds (e.g., placing a blanket under the mattress).
*   **Older Children:** Lifestyle advice includes weight reduction (if obese) and avoidance of known triggers (e.g., spicy foods, alcohol, smoking).

**2. Pharmacological Therapy:**
*   **Antacids and Alginates:** Infant Gaviscon (alginate-containing antacid) can be added to feeds to form a protective barrier and reduce acidity.
*   **Acid Blockade:** 
    *   **H2 receptor antagonists**: E.g., [[ranitidine]] or [[famotidine]] are used to relieve symptoms and promote mucosal healing.
    *   **Proton pump inhibitors (PPIs)**: E.g., [[omeprazole]] or [[lansoprazole]]. Used for moderate to severe disease, erosive oesophagitis, or cases unresponsive to H2 blockers.
*   **Prokinetics:** Drugs like [[domperidone]] (a dopamine antagonist) or low-dose [[erythromycin]] may be used to stimulate gastric motility and emptying, though long-term efficacy evidence in children is unconvincing.

**3. Surgical Management:**
*   **Fundoplication**: The most common procedure is the Nissen fundoplication, where the fundus of the stomach is wrapped around the lower oesophagus to strengthen the cardiac sphincter.
*   *Indications:* Reserved for severe, life-threatening GORD unresponsive to maximal medical therapy, cases with severe recurrent aspiration pneumonia, or children with significant underlying neurological impairment (e.g., severe cerebral palsy).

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
