---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 429
---

# Amyloidosis of Heart

### Cardiac Amyloidosis
Cardiac amyloidosis is a condition characterized by the extracellular deposition of misfolded, insoluble fibrillar proteins (amyloid) within the heart tissues. These amyloid deposits can occur as part of a systemic amyloidosis or as a localized form of the disease.

#### Etiology and Biochemical Classification
The heart can be involved in various biochemical forms of [[amyloidosis]], which present in different clinical settings:
*   **Primary Systemic Amyloidosis (AL amyloid):** The most common systemic form to involve the heart, frequently associated with plasma cell dyscrasias such as [[multiple myeloma]].
*   **Senile Systemic Amyloidosis / Senile Cardiac Amyloidosis (ATTR amyloid):** Associated with aging, predominantly involving the heart due to the deposition of normal or mutant transthyretin.
*   **Isolated Atrial Amyloidosis (AANF amyloid):** A localized form where amyloid is derived from atrial natriuretic factor.
*   **Familial Amyloidotic Polyneuropathy:** Due to mutant transthyretin (ATTR), this heredofamilial form also frequently involves the heart.
*   **Secondary Systemic Amyloidosis ([[AA related Amyloidosis|AA amyloid]]):** Associated with [[chronic inflammation]]; the heart may be involved, though less commonly than in the primary form.

*Mnemonic to remember the major amyloid types affecting the heart: "PAST"*
*   **P**rimary (AL amyloid)
*   **A**trial localized (AANF amyloid)
*   **S**econdary (AA amyloid)
*   **T**ransthyretin-related (ATTR amyloid)

#### Pathogenesis and Pathophysiology
> [!warning] Diagram Alert
> A flowchart illustrating the progression from extracellular amyloid deposition in the myocardium to pressure atrophy, conduction system damage, and eventual restrictive cardiomyopathy
*   Amyloid deposits typically begin as focal accumulations within the subendocardium and the myocardium between the muscle fibers.
*   The progressive expansion of these myocardial deposits exerts physical compression on the adjacent cells, ultimately causing pressure atrophy of the myocardial fibers.
*   Involvement of the subendocardial region often damages the conduction system of the heart, explaining the electrocardiographic abnormalities and [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] observed in affected patients.
*   When amyloid accumulates in the walls of intramural arteries and arterioles, it can compress and occlude their lumens, leading to myocardial ischemia (a condition sometimes referred to as "small-vessel disease").

#### Morphological Features
##### Gross (Macroscopic) Features
*   The overall appearance of the heart can range from completely normal to being enlarged, firm, and rubbery.
*   While the cardiac chambers are typically of normal size, they can occasionally become dilated.
*   The ventricular walls are frequently thickened.
*   Small, semitranslucent nodules that distinctly resemble drips of wax may be visible on the atrial endocardial surface, most particularly on the left side.

##### Microscopic (Histological) Features
*   Histologic examination reveals amorphous, structureless, and hyaline eosinophilic deposits of amyloid.
*   These deposits are primarily found in the interstitium, conduction tissue, cardiac valves, endocardium, pericardium, and within the walls of small intramural coronary arteries.
*   Progressive accumulation encroaches on adjacent parenchymal cells, producing distinct pressure atrophy.

| Staining Technique | Description |
| :--- | :--- |
| **Routine Stain** | Appears as an amorphous, eosinophilic, hyaline extracellular substance on hematoxylin and eosin stains. |
| **[[Mycobacterial Arthritis#Special Stains\|Special Stains]]** | Congo red stain imparts a pink-red color under ordinary light. |
| **Polarizing Microscopy** | Congo red-stained tissue characteristically demonstrates an apple-green birefringence due to the cross-beta-pleated sheet configuration. |
| **Alternative Stains** | Sulfated Alcian blue can also be used to distinguish amyloid accumulations. |

#### Clinical Features and Complications
Cardiac amyloidosis has a highly variable clinical presentation, heavily dependent on the exact location of the amyloid deposits (e.g., interstitium, coronary vasculature, or conduction system).
*   **[[Restrictive Cardiomyopathy]]:** This is the most frequent clinical pattern, which can closely masquerade as chronic constrictive pericarditis.
*   **Congestive Heart Failure:** Patients often present with an insidious onset of [[heart failure]].
*   **Arrhythmias and Conduction Disturbances:** These are among the most serious complications of the disease and may ultimately prove fatal.
*   **Myocardial Ischemia:** Results from the narrowing of the intramural coronary arteries.
*   **Asymptomatic Presentation:** Occasionally, the disease may be entirely asymptomatic, detected only as an incidental finding.
*   **Mimicry:** It may also present with features that mimic [[ischemic heart disease]] or [[valvular heart disease]] depending on where the deposits predominantly occur.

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
