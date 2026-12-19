---
status: pending
tags: []
subject: Dermatology
topic: Autoinflammatory Syndromes
up: 190
---

# Cryopyrin-Associated Periodic Syndromes

### Cryopyrin-Associated Periodic Syndromes (CAPS)

**Overview and Genetics**
*   Cryopyrin-associated periodic syndromes (CAPS) are a group of three autoinflammatory syndromes. 
*   They are caused by dysregulation of the [[Natural Killer Cells|innate immune system]].
*   **Inheritance:** The three classic syndromes follow an autosomal dominant inheritance pattern and are directly linked to mutations in the NLRP3 gene.
*   *Variant:* A second form of familial cold autoinflammatory syndrome exists with similar clinical findings but is instead related to mutations in the NALP12 gene.

**General Features of Autoinflammatory Syndromes**
*   They most often present in children and are characterized by recurrent bouts of systemic inflammation.
*   **Systemic Symptoms:** Typically include [[fever]] and manifestations affecting the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], eyes, chest, musculoskeletal system, and [[central nervous system]].
*   **Cutaneous Manifestations:** Inflammatory skin lesions are highly prominent and may present as acne, [[Adnexal Tumours|pyoderma gangrenosum]], erysipelas-like lesions, and urticaria-like lesions.
*   **Diagnostic Clues:** A family history positive for unexplained [[Sensorineural Deafness|deafness]], multiorgan amyloidosis, or [[Acute renal failure|renal failure]] should raise clinical suspicion for these disorders.

> [!warning] Diagram Alert
> flowchart illustrating the single genetic mutation in the NLRP3 gene branching into the three different clinical phenotypes of CAPS based on increasing severity

### The Three Clinical Phenotypes of CAPS

The three syndromes represent a continuum of severity, ranging from mild cold-induced flares to severe neonatal multisystemic disease.

| **Condition** | **Onset & Triggers** | **Key Clinical Features** | **Complications & Unique Signs** |
| :--- | :--- | :--- | :--- |
| **Familial cold autoinflammatory syndrome** | Elicited by generalized exposure to cold. | • Fever<br>• Cold urticaria<br>• [[Conjunctivitis]]<br>• Arthralgia | Generally the mildest form; self-resolving flares upon warming. |
| **Muckle-Wells syndrome** | Most often manifests in adolescence. | • Acute febrile inflammatory episodes<br>• Abdominal pain<br>• [[Arthritis]]<br>• [[Urticaria]] | • [[Hearing loss]]<br>• High risk of multiorgan amyloidosis. |
| **Neonatal-onset multisystem inflammatory disease (NOMID)** | Neonatal onset. | • Fever<br>• Urticarial rash<br>• Deforming arthritis<br>• [[Acute Bacterial Meningitis\|Chronic meningitis]]<br>• [[Anterior Uveitis\|Uveitis]] | • [[Sensorineural hearing loss]]<br>• Dysmorphic facial appearance<br>• [[Clubbing]] of fingers<br>• Mild mental retardation<br>• [[Papilledema]]. |

### Mnemonics

To remember the three CAPS conditions in order from mildest to most severe, think **"Family Meets Neonate"**:
*   **F**amily: Familial cold autoinflammatory syndrome
*   **M**eets: Muckle-Wells syndrome
*   **N**eonate: Neonatal-onset multisystem inflammatory disease

To recall the shared and distinguishing features across the CAPS spectrum, use the acronym **CAPS**:
*   **C**old-triggered urticaria and conjunctivitis (Familial cold autoinflammatory syndrome)
*   **A**myloidosis and **A**bdominal pain (Muckle-Wells syndrome)
*   **P**apilledema and **P**henotypic changes/Polyarthritis (NOMID)
*   **S**ensorineural hearing loss (Muckle-Wells syndrome & NOMID)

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
