---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 423
---

# Endocarditis of Systemic Lupus Erythematosus

### Endocarditis of Systemic Lupus Erythematosus (Libman-Sacks Endocarditis)

**Libman-Sacks endocarditis**, also known as **atypical verrucous endocarditis**, is a non-infective cardiac manifestation prominently associated with **[[Systemic Lupus Erythematosus]]** (SLE). It is characterized by the formation of **sterile vegetations** on the cardiac valves and endocardium. 

#### Pathogenesis
The exact mechanism is rooted in the underlying autoimmune nature of **collagen vascular diseases**. 
*   It is triggered by **immune complex deposition** in the endocardium.
*   Subsequent **complement activation** and recruitment of Fc receptor-bearing cells lead to intense localized inflammation and the formation of **fibrinoid material**.
*   *Note:* The incidence of this condition has significantly decreased since the widespread therapeutic use of **[[Topical and Systemic Corticosteroids|corticosteroids]]**.

#### Gross Pathology
The macroscopic appearance of the affected valves is highly characteristic and helps differentiate it from other forms of endocarditis.
*   **Size and Appearance:** **Vegetations** are typically small (1 to 4 mm in diameter), single or multiple, granular, pink, and warty (verrucous).
*   **Location:** This is the most distinguishing feature. Vegetations distinctively occur on **both surfaces of the valve leaflets** (the surface and the undersurface), extending into the valve pockets and onto the adjacent **ventricular endocardium** and **atrial endocardium**. 
*   **Valves Involved:** The **mitral valve** and **tricuspid valve** are most frequently affected.
*   **Healing:** Unlike the severely deforming lesions of rheumatic heart disease, healed lesions of Libman-Sacks endocarditis typically do not produce significant **valvular deformity**.

> [!warning] Diagram Alert
> macroscopic and microscopic features of Libman-Sacks endocarditis showing warty vegetations on both surfaces of the mitral valve leaflet and underlying tissue inflammation with haematoxylin bodies

#### Microscopic Features
Histopathological examination is essential for a definitive diagnosis and reveals the following pathognomonic triad:
1.  **Vegetation Composition:** The verrucae are composed of sterile **fibrinoid material** intimately mixed with **[[Coagulation Cascade)|fibrin]]** and **platelet thrombi**. Bacteria are entirely absent.
2.  **Underlying Valve Changes:** The underlying endocardium exhibits **fibrinoid necrosis**, swelling of collagen, and active **capillary proliferation**.
3.  **Inflammatory Infiltrate:** A robust acute and chronic inflammatory infiltrate is present, consisting of **histiocytes**, **plasma cells**, **[[lymphocytes]]**, and **[[Leukocyte Classification#Neutrophils|neutrophils]]**. 
4.  **Pathognomonic Cells:** The presence of **haematoxylin bodies of Gross** is diagnostic. These are dense, homogeneous basophilic inclusions resulting from nuclear denaturation by antinuclear antibodies, and they represent the tissue counterparts of circulating **LE cells** (Lupus Erythematosus cells). Typical **Aschoff bodies** are *never* seen.

#### Clinical Consequences
*   Usually clinically silent or overshadowed by other systemic manifestations of SLE.
*   May result in mild to moderate **mitral regurgitation** due to the presence of vegetations interfering with valve closure.
*   Occasionally complicated by superimposed **[[infective endocarditis]]**.
*   Frequently associated with underlying **fibrinous pericarditis** or **serofibrinous pericarditis** with **[[pericardial effusion]]** due to generalized SLE serositis.

---

### Differential Diagnosis of Valvular Vegetations

Distinguishing **Libman-Sacks endocarditis** from other forms of vegetative endocarditis is a high-yield diagnostic skill.

| Feature | **Libman-Sacks Endocarditis** (SLE) | **Rheumatic Endocarditis** (RHD) | **[[Nonbacterial Thrombotic Endocarditis]]** (NBTE) | **Infective Endocarditis** |
| :--- | :--- | :--- | :--- | :--- |
| **Vegetation Size** | Small (1–4 mm) | Small (1–3 mm) | Small (1–5 mm) | Large, bulky, friable |
| **Typical Location** | **Both surfaces** of valve leaflets, adjacent endocardium | Along the **line of closure** of leaflets | Along the **line of closure** of leaflets | Any surface, can erode into myocardium |
| **Valves Affected** | Mitral and Tricuspid | Mitral alone, or Mitral + Aortic | Mainly Mitral, less often Aortic | Mitral, Aortic (R-sided in IV drug users) |
| **Microscopy (Vegetation)** | Fibrin, platelet thrombi, **sterile** | Fibrin, platelet thrombi, **sterile** | Fibrin, platelets, **sterile** | Fibrin, platelets, **colonies of bacteria/organisms** |
| **Microscopy (Underlying Tissue)** | **Fibrinoid necrosis**, severe inflammation, **haematoxylin bodies** | Edema, chronic inflammation, **Aschoff bodies** | Swollen collagen, **no significant inflammation** | Tissue destruction, abscesses, non-specific inflammation |
| **Outcome/Healing**| Minimal or no permanent deformity | Severe deformity, fusion ("fish-mouth" stenosis) | Bland, harmless locally, but high embolic risk | Severe valve destruction, perforation, abscess |

---

### Mnemonic for Libman-Sacks Endocarditis

To easily recall the core features, remember **L-S-L-S**:
*   **L** = **Lupus** (associated with SLE)
*   **S** = **Sterile** (nonbacterial)
*   **L** = **Located** on **BOTH** sides (surfaces of the valve)
*   **S** = **Small** (1-4 mm vegetations)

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
