---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Oesophagus
up: 298
---
# Oesophageal Hematoma
**Oesophageal hematoma** is a rare condition characterized by the accumulation of blood within the wall of the oesophagus, typically separating the mucosa from the muscularis propria. It represents an intermediate injury in the spectrum of barotrauma, lying between a mucosal tear (Mallory-Weiss syndrome) and a full-thickness rupture (Boerhaave's syndrome).
### Aetiology and Risk Factors
The formation of a hematoma is usually precipitated by a sudden increase in intra-oesophageal pressure or direct trauma to the oesophageal lining.
**1. Spontaneous (Barotrauma)**
*   **Emetogenic Injury:** Sudden rise in intrathoracic/intra-abdominal pressure due to forceful vomiting, retching, or coughing.
*   **"Oesophageal Apoplexy":** Spontaneous bleeding without obvious mechanical trigger, often in elderly patients.
**2. Iatrogenic (Trauma)**
*   **Instrumentation:** Complication of diagnostic or therapeutic [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|endoscopy]] (e.g., dilatation, variceal sclerotherapy, or transoesophageal echocardiography).
*   **Foreign Body:** Ingestion of sharp objects causing localized trauma.
**3. Coagulopathy**
*   Patients on **anticoagulants** or antiplatelet therapy.
*   Underlying bleeding disorders (e.g., haemophilia, [[Drug Induced Thrombocytopenia|thrombocytopenia]]).
*   Chronic liver disease causing clotting abnormalities.
### Clinical Features
The classic presentation is often referred to as the **Triad of Oesophageal Hematoma**:
1.  **Retrosternal Chest Pain:** Sudden onset, severe, often mimicking [[Myocardial Infarction)|myocardial infarction]] or [[aortic dissection]].
2.  **Dysphagia/Odynophagia:** Diffculty or pain upon swallowing due to luminal compression by the hematoma.
3.  **Haematemesis:** Vomiting of fresh or altered blood. This may be minor compared to Mallory-Weiss tears.

**Other Signs:**
*   **Epigastric pain:** May radiate to the back.
*   **Signs of Hypovolemia:** Tachycardia or hypotension in severe cases (though less common than in variceal bleeds).
### Differential Diagnosis
It is crucial to distinguish oesophageal hematoma from other life-threatening chest and abdominal conditions:
*   **Cardiac:** Myocardial Infarction, Angina.
*   **Vascular:** Aortic Dissection, Pulmonary Embolism.
*   **Oesophageal:**
    *   Boerhaave’s syndrome (Oesophageal perforation).
    *   Mallory-Weiss syndrome (Mucosal tear).
    *   Impacted Foreign body.
*   **Abdominal:** [[Peptic Ulcer Disease|Peptic Ulcer]] perforation, [[Acute Pancreatitis]].
### Investigations
**1. Computed Tomography (CT) - Chest/Abdomen**
*   **Gold Standard** for diagnosis.
*   **Findings:**
    *   Thickened oesophageal wall.
    *   Intramural high-attenuation mass (blood) causing luminal narrowing.
    *   "Double-barrel" appearance (concentric rings).
    *   Helps exclude perforation (pneumomediastinum) and aortic dissection.

**2. Upper GI Endoscopy (OGD)**
*   **Findings:** Large, blue-purple, submucosal swelling protruding into the lumen.
*   **Utility:** Can rule out other causes of bleeding like [[Oesophageal Ulcers and Varicosities#Oesophageal Varices|oesophageal varices]] or malignancy.
*   **Caution:** Should be performed carefully to avoid rupturing the hematoma.

**3. Barium Swallow**
*   **Findings:** "Mucosal stripe sign" or a long, smooth filling defect.
*   Less commonly used now due to the superiority of CT.

> [!warning] Diagram Alert
> Cross-section of the oesophagus showing layers (mucosa, submucosa, muscularis). A pocket of blood (hematoma) is depicted expanding the submucosal space, compressing the lumen, distinct from a full perforation.
### Management
The majority of cases are managed conservatively, as the hematoma usually reabsorbs spontaneously.
**Conservative Management (Standard of Care)**
*   **NPO (Nil Per Os):** Rest the oesophagus to prevent further trauma.
*   **Intravenous Fluids:** To maintain hydration.
*   **Correction of Coagulopathy:** Reversal of anticoagulation, transfusion of [[Blood|Fresh Frozen Plasma]] (FFP) or platelets if indicated.
*   **Analgesia:** Adequate pain control.
*   **Antibiotics:** May be used if there is concern for superinfection or micro-perforation.
*   **Nutritional Support:** Total Parenteral Nutrition (TPN) or careful nasojejunal feeding may be required in prolonged cases.

**Surgical/Interventional Management**
*   **Indications:** Rarely required. Reserved for:
    *   Massive, uncontrolled haemorrhage.
    *   Progression to full-thickness perforation (mediastinitis).
    *   Large hematomas causing severe airway obstruction or unremitting obstruction.
*   **Procedure:** Thoracotomy with evacuation of clots or haemostasis.
### Prognosis
*   **Excellent:** Most uncomplicated cases resolve spontaneously within 1–3 weeks.
*   **Recurrence:** Rare, unless the underlying coagulopathy persists.
### Mnemonic for Causes
**V-I-P**
*   **V**omit (Emetogenic/Spontaneous)
*   **I**nstrumentation (Iatrogenic)
*   **P**latelet disorders (Coagulopathy)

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
