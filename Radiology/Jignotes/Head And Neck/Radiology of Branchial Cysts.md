---
status: pending
tags: []
subject: Radiology
topic: Head And Neck
up: 161
---
# Radiology of Branchial Cysts

Branchial cleft cysts are congenital neck lesions resulting from the incomplete obliteration of the embryonic branchial (pharyngeal) apparatus. They typically present as palpable, lateral, firm-to-soft neck masses in children and young adults, but their exact location and imaging features depend heavily on their arch of origin. 

## Types and Anatomical Locations
Branchial anomalies are classified based on the specific embryonic arch from which they arise.

### 1. First Branchial Cleft Cyst
*   **Incidence:** Rare.
*   **Location:** Occurs in the preauricular region, or superficial to, within, or deep to the parotid gland. They can also be found posterior or inferior to the angle of the mandible.
*   **Key Associations:** They are frequently associated with a sinus tract extending to the middle ear, or the medial and lateral external auditory canal (EAC).

### 2. Second Branchial Cleft Cyst
*   **Incidence:** By far the most common type, accounting for approximately 95% of all branchial cleft anomalies.
*   **Location:** Classically located in the lateral neck. Their signature anatomical location is posterior to the submandibular gland, lateral to the carotid space (superficial to the common carotid artery and internal jugular vein), and anteromedial to the sternocleidomastoid (SCM) muscle. 
*   **Demographics:** Most commonly diagnosed as a cystic mass in a child or young adult.

### 3. Third Branchial Cleft Cyst
*   **Incidence:** Very rare.
*   **Location:** Found posterolateral to the carotid space, typically in the lower neck.

### 4. Fourth Branchial Cleft Cyst
*   **Incidence:** Extremely rare.
*   **Location:** Presents as a cystic mass located adjacent to or completely within the thyroid gland.
*   **Key Associations:** Much more common on the left side (L>R). Can present with a fistula to the skin or trigger recurrent suppurative thyroiditis (presenting as an intrathyroid abscess). They often maintain an anatomical connection to the pyriform sinus.

### Fun Mnemonic for Locations!
**F**our **B**ranchial **C**lefts:
*   **1st: F**acial (Preauricular / Parotid / Ear)
*   **2nd: S**tandard (Below jaw, Beside Sternocleidomastoid)
*   **3rd: C**arotid's shadow (Posterolateral to carotid space)
*   **4th: T**hyroid territory (Intrathyroid / Pyriform sinus)

## Radiological Imaging Features

The radiological appearance of a branchial cyst heavily depends on whether it is a simple, uncomplicated cyst or if it has undergone recurrent infection and inflammation.

### Ultrasound (First-line modality for children)
*   **Uncomplicated Cyst:** Appears as a well-defined, anechoic (fluid-filled) lesion with classical posterior acoustic enhancement.
*   **Complicated/Proteinaceous Cyst:** May contain internal echoes representing proteinaceous debris or purulent material from an active or prior infection.

### Computed Tomography (CT)
*   **Uncomplicated Cyst:** Presents as a thin-walled, well-defined mass with fluid attenuation (low density).
*   **Complicated Cyst:** When infected or inflamed, the cyst becomes thick-walled and ill-defined, showing heterogeneous enhancement of the capsule.
*   **Specific Technique (4th Arch):** For a suspected 4th branchial cleft cyst, CT is the best modality, and administering oral barium can beautifully demonstrate the anatomical connection from the cyst to the pyriform sinus.

### Magnetic Resonance Imaging (MRI)
*   **Standard Appearance:** Shows classic fluid characteristics: low signal intensity (dark) on T1-weighted images and high signal intensity (bright) on T2-weighted images.
*   **Proteinaceous Contents:** If the cyst is filled with thick, proteinaceous material rather than simple fluid, it may demonstrate variable T1 signal (often bright) and can be easily mistaken for solid neurogenic tumours on both CT and MRI.

## Differential Diagnosis

It is vital to distinguish branchial cleft cysts from other lateral and midline neck masses, especially when complications like infection alter their appearance.

| Differential Diagnosis | Key Distinguishing Features |
|---|---|
| **Metastatic or Suppurative Lymph Nodes** | • Infected branchial cysts (thick-walled, ill-defined, heterogeneous) mimic necrotic or metastatic lymph nodes (e.g., from squamous cell carcinoma). <br><br> • Fine Needle Aspiration (FNA) is highly indicated in these cases to definitively rule out a metastatic node. |
| **Nerve Sheath Tumours (Schwannoma/Neuroma)** | • Branchial cysts with highly proteinaceous contents can look solid and mimic neuromas on CT and MRI. <br><br> • Neuromas typically separate the carotid artery and internal jugular vein, whereas 2nd branchial cysts lie superficial to them. |
| **Lymphangioma (Cystic Hygroma)** | • Congenital lymphatic malformation that is typically multilocular, multiseptated, and often insinuates across multiple neck spaces. <br><br> • Branchial cysts, by contrast, are typically simple and unilocular. |
| **Thyroglossal Duct Cyst** | • Located strictly in the midline (or slightly paramedian) and moves with swallowing. <br><br> • Branchial cysts are distinctly lateral neck masses. |

## Clinical Takeaways for Exams
*   Always identify the relationship to the Sternocleidomastoid (SCM) muscle and Carotid Space. A cystic mass anteromedial to the SCM and lateral to the carotid sheath is a **2nd branchial cleft cyst** until proven otherwise.
*   An infected cyst loses its simple anechoic/thin-walled properties and requires **FNA** to differentiate from a necrotic metastatic node.
*   Recurrent left-sided thyroid abscesses in a child or young adult point directly to a **4th branchial cleft cyst**.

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
