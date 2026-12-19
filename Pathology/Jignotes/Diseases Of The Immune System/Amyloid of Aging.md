---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 198
---

# Amyloid of Aging

### Overview of Amyloid of Aging

In the context of aging, [[amyloidosis]] represents a localized or systemic tissue injury caused by the extracellular deposition of misfolded fibrillar proteins. Age-related amyloidosis primarily manifests in two distinct clinicopathological forms: **Senile Systemic Amyloidosis** (predominantly affecting the cardiovascular system) and **Senile Cerebral Amyloidosis** (affecting the central nervous system). 

---

### Senile Systemic (Cardiac) Amyloidosis

This form of amyloidosis is a systemic condition of the elderly, but the clinical manifestations are overwhelmingly localized to the heart.

*   **Major Fibril Protein:** ATTR (Amyloid transthyretin).
*   **Precursor Protein:** Normal (wild-type) transthyretin (TTR). This is in direct contrast to familial amyloidotic neuropathies, which are caused by *mutant* transthyretin.
*   **Primary Organ Involved:** [[Heart]].

#### Morphology of Cardiac Involvement
*   **Gross Appearance:** The heart may appear enlarged and firm, but frequently shows no significant macroscopic changes on initial inspection.
*   **Microscopic Features:** 
    *   Deposits begin as focal subendocardial accumulations.
    *   Amyloid accumulates within the myocardium, specifically between the individual myocardial fibers.
    *   Progressive expansion of these deposits leads to pressure atrophy of the adjacent myocardial fibers.

#### Clinical Consequences
*   **Heart Failure:** Patients commonly present with an insidious onset of [[Heart failure|congestive heart failure]].
*   **Cardiomyopathy:** The stiffening of the ventricular walls by amyloid deposits produces a restrictive pattern of cardiomyopathy (restrictive cardiomyopathy), which may clinically masquerade as chronic constrictive pericarditis.
*   **Electrical Disturbances:** Deposition of amyloid in the subendocardium frequently damages the cardiac conduction system. This accounts for electrocardiographic abnormalities, conduction disturbances, and severe [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] that can prove fatal.

---

### Senile Cerebral Amyloidosis

This localized form of amyloidosis is restricted to the central nervous system and is a hallmark pathologic finding in aging brains and specifically in [[Alzheimer's disease]].

*   **Major Fibril Protein:** A$\beta$ amyloid (Beta-amyloid protein).
*   **Precursor Protein:** Amyloid precursor protein (APP).
*   **Associated Conditions:** Senility and Alzheimer's disease.

#### Morphology and Pathologic Lesions
*   **Senile Neuritic Plaques:** The most conspicuous lesion in Alzheimer's disease. These are focal areas containing a central core of deposited A$\beta$ amyloid.
*   **Amyloid Angiopathy:** The identical A$\beta$ amyloid protein deposits heavily within the walls of cerebral blood vessels.

> [!warning] Diagram Alert
> flowchart showing the parallel pathways of age-related amyloidosis: wild-type transthyretin misfolding into ATTR in the heart versus amyloid precursor protein processing into beta-amyloid in the brain

---

### Comparative Summary of Age-Related Amyloidosis

| Feature | Senile Systemic (Cardiac) Amyloidosis | Senile Cerebral Amyloidosis |
| :--- | :--- | :--- |
| **Major Fibril Protein** | ATTR | A$\beta$ amyloid |
| **Precursor Protein** | Normal transthyretin | Amyloid precursor protein (APP) |
| **Primary Target Organ** | Heart | Brain |
| **Key Histopathology** | Interstitial deposits between myocardial fibers | Senile neuritic plaques, amyloid angiopathy |
| **Major Clinical Effect** | [[Restrictive cardiomyopathy]], arrhythmias | Dementia, Alzheimer's disease |

*Note: In all forms of amyloidosis, the deposits demonstrate apple-green birefringence when stained with Congo red and viewed under polarized light.*

---

### Mnemonics for Quick Recall

*   **ATTR** in the Heart: **A**ging **T**hickens **T**he **R**ight & left heart (Normal **T**rans**T**hy**R**etin causes senile cardiac amyloidosis).
*   **A$\beta$** in the Brain: **A**lzheimer's **B**rain (A-Beta) comes from **APP** (**A**myloid **P**laque **P**recursor).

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
