---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 422
---

# Nonbacterial Thrombotic Endocarditis

### Definition and Synonyms

Nonbacterial thrombotic endocarditis (NBTE) is a non-infective condition characterized by the deposition of small, sterile thrombi (vegetations) on the leaflets of the cardiac valves. 

The condition is also frequently referred to by several synonyms based on its clinical associations:
*   **Marantic endocarditis** or **cachectic endocarditis**: Due to its frequent association with severe wasting diseases.
*   **Terminal endocarditis**: As it is often found incidentally at autopsy in terminally ill patients.
*   **Endocarditis simplex**.

### Etiopathogenesis

The exact pathogenesis of NBTE remains incompletely understood, but it typically develops in the setting of endothelial injury or systemic alterations in blood coagulation. It is primarily associated with the following conditions:

*   **Hypercoagulable states**: This is the most common underlying factor. NBTE is frequently seen in patients with:
    *   Advanced malignancies, particularly mucinous adenocarcinomas (which can secrete procoagulant tissue factors into the circulation).
    *   Chronic debilitating diseases, such as chronic tuberculosis and [[Acute renal failure|renal failure]].
    *   Chronic sepsis and disseminated intravascular coagulation (DIC).
*   **Endocardial trauma**: Localized injury to the valve endothelium can serve as a nidus for thrombus formation, even in young and well-nourished patients. Causes include:
    *   Indwelling intravascular catheters (e.g., pulmonary artery catheter).
    *   Hemodynamic trauma to the valves.
*   **Other associated conditions**: Allergy, vitamin C deficiency, and concurrent [[deep vein thrombosis]].

### Morphologic Features

> [!warning] Diagram Alert
> Gross and microscopic appearance of nonbacterial thrombotic endocarditis showing small, bland vegetations along the line of closure of the valve leaflet

**Gross Pathology**
*   **Vegetation Size and Appearance**: The characteristic lesions are small, sterile vegetations measuring 1 to 5 mm in diameter.
*   **Location**: They can be single or multiple and typically form along the line of closure of the valve leaflets.
*   **Valves Involved**: The mitral valve is the most frequently affected, followed by the aortic valve, and occasionally the tricuspid valve.
*   **Texture**: The vegetations are bland, loosely attached, and more friable than the vegetations seen in rheumatic heart disease.
*   **Tissue Integrity**: Unlike infective endocarditis, the vegetations are nondestructive to the underlying valve tissue.

**Microscopic Pathology**
*   **Composition**: The vegetations are primarily composed of a bland thrombus made of [[Coagulation Cascade)|fibrin]] interwoven with red blood cells (RBCs), [[Functions of Blood\|white blood cells]] (WBCs), and [[platelets]].
*   **Sterility**: The lesions are completely sterile and devoid of bacteria or other microorganisms.
*   **Inflammatory Response**: A hallmark feature is the virtual absence of any inflammatory reaction within the vegetation or the adjacent valve tissue.
*   **Underlying Valve Changes**: The valve proper may exhibit swollen collagen, fibrinoid change, and capillary proliferation, but lacks a significant inflammatory cell infiltrate.

### Complications and Sequelae

While the local effects on the cardiac valves are typically trivial and nondestructive, the friable and loosely attached nature of the vegetations poses a significant clinical threat.
*   **Systemic emboli**: Fragments of the sterile thrombi can easily detach and travel through the systemic circulation.
*   **[[Infarction]]**: Embolization frequently leads to significant, non-septic (bland) infarcts in vital organs, most notably the brain, heart, [[Anantomical development of lungs|lungs]], [[spleen]], and kidneys.

### Comparison of Major Forms of Endocarditis

| Feature | Rheumatic Endocarditis | Libman-Sacks Endocarditis | Nonbacterial Thrombotic Endocarditis | [[Infective Endocarditis]] |
| :--- | :--- | :--- | :--- | :--- |
| **Vegetation Size** | Small (1-3 mm) | Small (1-4 mm) | Small (1-5 mm) | Large, bulky, and friable |
| **Location on Valve** | Along the line of closure | Both surfaces of the valve leaflets | Along the line of closure | Any surface; can extend to adjacent endocardium |
| **Composition** | Fibrin and platelet thrombi; no bacteria | Fibrinoid material, fibrin, platelets; no bacteria | Bland thrombus (fibrin, platelets, RBCs); no bacteria | Fibrin, platelets, inflammatory cells, and bacterial colonies |
| **Inflammatory Reaction** | Present (Aschoff bodies, mononuclear infiltrate) | Present (Fibrinoid necrosis, hematoxylin bodies, mixed infiltrate) | **Absent** (No significant inflammatory infiltrate) | Present (Acute and chronic inflammatory cells, necrosis, abscesses) |
| **Valve Destruction** | Deformity and scarring over time | Minimal long-term deformity | **Nondestructive** | Highly destructive (ulcerations, ring abscesses) |

### Mnemonic for NBTE Associations

To remember the classic clinical associations of NBTE, remember the word **MAC**:
*   **M** - **M**alignancy (especially mucinous adenocarcinomas)
*   **A** - **A**dvanced wasting diseases (cachexia/terminal illnesses)
*   **C** - **C**oagulopathy (hypercoagulable states) & **C**atheter trauma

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
