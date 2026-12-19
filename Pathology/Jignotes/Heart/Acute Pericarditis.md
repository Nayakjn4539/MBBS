---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 431
---

# Acute Pericarditis

Acute Pericarditis refers to the acute inflammatory involvement of the pericardium, the serous membranous sac surrounding the heart. It is a common cardiac response to varied infectious, immunological, and ischemic insults.

### Classification

Based on the nature of the inflammatory exudate, Acute Pericarditis is morphologically classified into four main types:
1. **Serous pericarditis**
2. **Fibrinous pericarditis** (or **serofibrinous pericarditis**)
3. **Purulent pericarditis** (or **fibrinopurulent pericarditis**)
4. **Haemorrhagic pericarditis**

### Etiology and Routes of Spread

Acute Pericarditis is frequently caused by infectious agents. The primary culprits are pyogenic bacteria, such as *Staphylococci*, *Streptococci*, and *Pneumococci*. Less frequently, the inflammation may be caused by fungi and parasites.

**Routes of Spread to the Pericardium:**
Infection can breach the pericardial cavity via several distinct mechanisms:
*   **Direct extension:** Spread from neighboring inflammatory foci (e.g., empyema of the pleural cavity, lobar pneumonia, [[infective endocarditis]], and mediastinal infections).
*   **Haematogenous spread:** Dissemination of pathogens via the bloodstream from distant infected sites.
*   **Lymphatic permeation:** Spread through local lymphatic channels.
*   **Direct implantation:** Introduction of microorganisms directly into the pericardial space during cardiac surgery.

> **Mnemonic:** To remember the common routes of spread, use the acronym **DHL-I** (DHL delivers Infections to the heart):
> *   **D**irect extension
> *   **H**aematogenous spread
> *   **L**ymphatic permeation
> *   **I**mplantation (Surgical)

> [!warning] Diagram Alert
> Flowchart illustrating the four major routes of infection spread to the pericardial cavity: Direct extension, Haematogenous, Lymphatic, and Direct Implantation

### Important Clinical Associations and Pathologic Presentations

#### 1. Myocardial Infarction (MI) Associated Pericarditis
*   **Early Sterile Pericarditis:** A sterile fibrinous pericarditis commonly appears around the second day overlying transmural infarcts. It may be associated with [[pericardial effusion]], but it often resolves spontaneously and is generally of no significant functional consequence. 
*   **Dressler syndrome (Postmyocardial Infarction Syndrome):** This syndrome occurs in approximately 3 to 4% of patients, typically developing 1 to 6 weeks after an attack of acute myocardial infarction. It is believed to be an autoimmune reaction mounted against the necrotic cardiac muscle, characterized by pneumonitis, [[fever]], [[pericarditis]], and pleurisy. It is typically managed with aspirin, NSAIDs, or corticosteroids.

#### 2. Rheumatic Fever
*   During [[acute rheumatic fever]], diffuse inflammation can involve all three layers of the heart (pancarditis), including the pericardium.
*   This classically manifests as fibrinous pericarditis, widely recognized for its macroscopic "bread and butter" appearance due to the shaggy, irregular fibrinous exudate deposited between the visceral and parietal layers of the pericardium.

#### 3. Systemic Lupus Erythematosus (SLE)
*   Symptomatic or asymptomatic pericardial involvement occurs frequently, seen in up to 50% of patients with [[Systemic Lupus Erythematosus]].
*   Cardiac involvement manifesting as Atypical verrucous endocarditis (Libman-Sacks endocarditis) is frequently associated with concurrent fibrinous pericarditis or serofibrinous pericarditis, often accompanied by pericardial effusion.

#### 4. Bacterial (Infective) Endocarditis
*   Severe and invasive bacterial infections of the heart valves can erode through the underlying myocardium and breach the pericardial space.
*   This invasive complication can directly result in suppurative pericarditis (or purulent pericarditis), marking a major cardiac complication of bacterial endocarditis.

### Summary of Characteristic Forms

| Type of Pericarditis | Characteristic Features and Clinical Associations |
| :--- | :--- |
| **Fibrinous pericarditis** | Classically seen in [[Rheumatic Fever]] exhibiting a "bread and butter" appearance; also develops early over transmural infarcts and in Systemic Lupus Erythematosus. |
| **Serofibrinous pericarditis** | Often encountered in conjunction with Libman-Sacks endocarditis in patients with SLE. |
| **Suppurative pericarditis** | Characterized by frankly purulent exudate; develops as a complication of bacterial endocarditis or contiguous spread from adjacent pyogenic lung and pleura infections. |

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
