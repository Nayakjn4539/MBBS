---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 505
---

# Incontinentia peigmenti

### [[Incontinentia Pigmenti]] (Bloch-Sulzberger Disease)

**Overview**
Incontinentia pigmenti is a rare, X-linked dominant multisystem disorder that predominantly affects [[Trichomoniasis#Females|females]]. It is characterized by progressive [[Toxic Epidermal Necrolysis#Cutaneous Manifestations|cutaneous manifestations]] alongside variable involvement of the teeth, eyes, and central nervous system. 

**Clinical Manifestations**
The disease is multisystemic, but the skin findings are the most prominent and evolve through a classic sequence. 

**1. Cutaneous Stages**
Skin lesions characteristically occur in four sequential stages, though they may overlap:
*   **Stage 1: Vesicular stage** 
    *   Often present at birth or in early infancy.
    *   Characterized by multiple crusted vesicular lesions, frequently distributed over the limbs (e.g., right lower limb).
*   **Stage 2: Verrucous stage** 
    *   Development of wart-like (verrucous) plaques.
*   **Stage 3: Hyperpigmented stage** 
    *   Characterized by swirling macular hyperpigmentation.
*   **Stage 4: Hypopigmented stage** 
    *   Leaves behind pale, hairless, atrophic skin patches.

> [!warning] Diagram Alert
> visual timeline and progression of the four cutaneous stages of incontinentia pigmenti

**2. Extracutaneous Manifestations**
Because it is a multisystem disorder, patients can present with various other associated findings:
*   **Dental anomalies**: Abnormal dentition.
*   **Ocular anomalies**: Important to evaluate carefully. Incontinentia pigmenti serves as a key differential diagnosis for [[retinopathy of prematurity]] in infants. 
*   **Neurological anomalies**: Central nervous system involvement. 
*   **Developmental anomalies**: Can involve varying degrees of developmental delay.

**Management**
*   **Symptomatic care**: Management is largely supportive and tailored to the specific systemic anomalies present (e.g., dermatologic care for blisters, ophthalmic monitoring, and neurologic support).
*   **Genetic counseling**: Crucial for the parents regarding the inheritance pattern and risks for future pregnancies.

***

**Mnemonic to Remember IP**

To remember the **4 Cutaneous Stages**, think: **V**ery **V**icious **H**yper **H**ypo
1. **V**esicular
2. **V**errucous
3. **H**yperpigmented
4. **H**ypopigmented

To remember the **Extracutaneous Organs**, think: **DON**
*   **D**ental
*   **O**cular (differential for ROP)
*   **N**eurological/Developmental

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
