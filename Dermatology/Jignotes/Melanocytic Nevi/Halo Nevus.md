---
status: pending
tags: []
subject: Dermatology
topic: Melanocytic Nevi
up: 279
---

# Halo Nevus

### Halo Nevus (Sutton's Nevus)

#### Definition
A halo nevus (also known as Sutton's nevus) is a specific type of [[melanocytic nevus]] characterized by the spontaneous development of a well-defined, symmetric ring of true depigmentation surrounding a central pigmented nevus. 

#### Clinical Evolution and Natural History
The natural course of a halo nevus spans over a period of many years, ultimately leading to spontaneous resolution. The classic evolution occurs in sequential stages:
1. **Halo Formation:** A symmetric zone of depigmentation appears around a pre-existing melanocytic nevus. 
2. **Nevus Involution:** The central pigmented nevus gradually fades and completely involutes (disappears) over months to years.
3. **Repigmentation:** The depigmented halo eventually regains its normal pigment, leaving behind normal-appearing skin.

> [!warning] Diagram Alert
> Clinical photograph or flowchart illustrating the three stages of halo nevus evolution: an initial pigmented nevus with a white halo, the progressive fading of the central nevus, and the eventual repigmentation of the entire area

#### Pathogenesis
*   It is considered an **autoimmune phenomenon** where the body's immune system mounts a targeted response against the nevus cells. 
*   This immune targeting results in the localized destruction of melanocytes, presenting clinically as a ring of true white skin.

#### Differential Diagnosis
When evaluating a depigmented patch or a halo around a lesion, it is crucial to differentiate it from other conditions that cause true depigmentation or hypopigmentation:

| Condition | Distinguishing Clinical Features |
| :--- | :--- |
| **Halo Nevus** | Symmetric depigmented halo around a benign-appearing melanocytic nevus. Evolves predictably over years. |
| **[[Vitiligo]]** | Manifests as true depigmentation, usually lacking a central nevus. Note: Patients with multiple halo nevi have a higher clinical association with vitiligo. |
| **[[Malignant Melanoma]]** | A critical differential. Malignant melanoma can also present with a depigmented halo, but the central lesion often shows atypical features (asymmetry, border irregularity, color variegation) and the halo is frequently irregular or eccentric. |
| **Nevus Depigmentosus** | Usually a congenital, stable area of hypopigmentation (partial loss of pigment) rather than the true depigmentation seen in a halo nevus. |

#### Clinical Management
*   **Observation:** Most lesions are entirely benign and can be safely monitored. Reassurance is the primary management for classic, symmetric halo nevi in children and young adults.
*   **Biopsy/Excision:** If the central nevus exhibits any atypical clinical features or signs of malignancy (e.g., changes in color, irregular borders, asymmetric halo), a complete surgical excision and histopathological examination are mandatory to rule out malignant melanoma. 

#### Mnemonic: The **HALO** of Sutton's Nevus
*   **H** - **H**ides the nevus (the central lesion eventually involutes and disappears)
*   **A** - **A**utoimmune destruction of melanocytes
*   **L** - **L**eaves a white ring (true depigmentation)
*   **O** - **O**bserve clinically (unless atypical features are present, then biopsy to rule out [[melanoma]])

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
