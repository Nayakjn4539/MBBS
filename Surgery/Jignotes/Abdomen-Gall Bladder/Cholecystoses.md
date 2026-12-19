---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Gall Bladder
up: 340
---

# Cholecystoses

**Cholecystoses** are a group of benign conditions affecting the gallbladder characterized by **hyperplastic changes** (proliferation of normal tissue components) and degenerative changes, rather than inflammation (cholecystitis) or neoplasia. 

These conditions involve the proliferation of the mucosa, muscle layer, or both, often associated with lipid deposits.

### Classification
The two most common and clinically relevant forms are:
1.  **Cholesterolosis** (Strawberry Gallbladder)
2.  **Adenomyomatosis** (Adenomyoma)

---

### 1. Cholesterolosis (Strawberry Gallbladder)

This condition is a metabolic abnormality of the gallbladder mucosa involving the deposition of lipids.

*   **Pathology:**
    *   It is characterized by the accumulation of **cholesterol esters** and triglycerides within **macrophages** (foam cells) in the submucosa and epithelial cells.
    *   It is a local disturbance in cholesterol metabolism.
    *   **Important:** There is **no correlation** between cholesterolosis and serum cholesterol levels (serum cholesterol is usually normal).

*   **Gross Appearance:**
    *   The mucosa appears hyperaemic (red) with yellow specks of lipid deposits.
    *   This gives the characteristic appearance of a **Strawberry Gallbladder**.
    *   The deposits may be diffuse or localized. Occasionally, they form pedunculated polyps known as **cholesterol polyps**.

*   **Association:**
    *   It is frequently associated with **Cholesterol stones** or mixed gallstones.

*   **Clinical Features:**
    *   Majority of patients are **asymptomatic**.
    *   Symptoms, if present, are usually due to associated gallstones (biliary colic).
    *   Rarely, a cholesterol polyp may detach and cause biliary obstruction.

*   **Imaging:**
    *   **Ultrasound:** May show cholesterol polyps (non-shadowing, fixed echoes). Diffuse cholesterolosis is often difficult to visualize unless polyps are present.

*   **Treatment:**
    *   **Asymptomatic:** No treatment required.
    *   **Symptomatic (or with stones):** [[Cholecystectomy]] (Laparoscopic).

> [!warning] Diagram Alert
> Draw a gallbladder opened up showing a red velvet-like surface with multiple small yellow specks, resembling the seeds on a strawberry. Label: Cholesterolosis / Strawberry Gallbladder

---

### 2. Adenomyomatosis

This is a hyperplastic cholecystosis involving both the mucosa and the muscular wall.

*   **Pathology:**
    *   **Hyperplasia:** There is proliferation of the surface epithelium (mucosa) and hypertrophy of the muscularis propria (muscle layer).
    *   **Rokitansky-Aschoff Sinuses:** The most characteristic feature. These are outpouchings or diverticula of the mucosa that penetrate through the thickened muscular layer, sometimes reaching the subserosa.
    *   Bile stasis within these sinuses can lead to the formation of sludge or small calculi (intramural stones).

*   **Types:**
    *   **Generalized:** Involving the entire gallbladder.
    *   **Segmental:** Involving a segment, often producing an "hourglass" deformity (annular stricture).
    *   **Localized (Fundal):** Confined to the fundus (creating a fundal nodule or adenomyoma).

*   **Clinical Features:**
    *   Often asymptomatic and found incidentally.
    *   May cause vague right upper quadrant pain or biliary colic, even in the absence of stones, due to excessive neuromuscular contraction.

*   **Imaging:**
    *   **Ultrasound (Diagnostic):** Shows thickening of the gallbladder wall.
    *   **Specific Sign:** The **"Comet-tail" artifact** or V-shaped reverberation echoes seen on ultrasound. This is caused by reflections from cholesterol crystals lodged within the Rokitansky-Aschoff sinuses.
    *   **MRI:** Can clearly visualize the intramural fluid-filled spaces (sinuses) appearing as the **"Pearl Necklace sign"**.

*   **Treatment:**
    *   **Asymptomatic:** Observation.
    *   **Symptomatic:** Cholecystectomy.

> [!warning] Diagram Alert
> Draw a cross-section of the gallbladder wall. Show the mucosa dipping deep into the thickened muscle layer forming flask-shaped pockets. Label these pockets as 'Rokitansky-Aschoff sinuses'.

---

### Comparison Table: Cholesterolosis vs. Adenomyomatosis

| Feature | Cholesterolosis | Adenomyomatosis |
| :--- | :--- | :--- |
| **Pathophysiology** | Lipid (cholesterol) deposition in submucosa | Hyperplasia of mucosa and muscle wall |
| **Key Histology** | Foam cells (lipid-laden macrophages) | Rokitansky-Aschoff sinuses |
| **Gross Appearance** | **Strawberry Gallbladder** (Red with yellow specks) | Thickened wall, mucosal outpouchings |
| **Ultrasound Sign** | Cholesterol polyps (non-shadowing) | **Comet-tail artifact** / V-shaped reverberation |
| **Serum Cholesterol**| Normal | Normal |
| **Main Indication for Surgery** | Associated Gallstones | Symptoms (Pain) or inability to rule out cancer |

---

### Other Rare Cholecystoses

*   **Typhoid Gallbladder:** While typically an infective state, chronic carriage can lead to structural changes. Usually treated with cholecystectomy to eradicate the carrier state.
*   **Porcelain Gallbladder:** Calcification of the gallbladder wall (usually due to chronic inflammation, but sometimes grouped here). It is a risk factor for **Gallbladder Carcinoma** and mandates cholecystectomy.
*   **Mucocele of Gallbladder:** Aseptic distension of the gallbladder due to obstruction of the cystic duct (usually by a stone), leading to reabsorption of bile pigment and secretion of mucus.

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
