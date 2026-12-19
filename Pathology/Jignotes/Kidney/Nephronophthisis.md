---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 725
---

# Nephronophthisis

*Note: The provided text classifies this condition broadly, so to provide a complete exam-ready response, the following detailed mechanisms and clinical features include external medical knowledge. Please independently verify this supplemental information.*

**Classification**
*   **Nephronophthisis** is classified as one of the cystic lesions of the kidney.
*   It is categorized under the umbrella of medullary cystic disease, often grouped clinically with medullary sponge kidney despite having a distinct pathogenesis.

**Definition and Genetics**
*   It is an autosomal recessive tubulointerstitial kidney disease and represents the most common genetic cause of [[Chronic renal failure|end-stage renal disease]] in childhood and adolescence.
*   **Mutations:** The disease is caused by mutations in *NPHP* genes (most commonly the *NPHP1* gene).
*   **Pathogenesis:** These genes encode for nephrocystins, which are critical structural and functional proteins localized to the primary cilia, basal bodies, and centrosomes of renal tubular epithelial cells. Because of this defect, the disorder is classified pathophysiologically as a ciliopathy.

> [!warning] Diagram Alert
> pathogenesis of ciliopathies showing mutated nephrocystin proteins at the primary cilium of a renal tubular epithelial cell

**Morphological Features**
**Gross Pathology:**
*   **Kidney Size:** The kidneys are typically small and contracted (which contrasts sharply with the massively enlarged kidneys seen in [[autosomal dominant polycystic kidney disease]]).
*   **Surface:** The capsular surface appears granular due to underlying scarring and fibrosis.
*   **Cyst Location:** Multiple small cysts (typically 1 to 15 mm in diameter) are characteristically concentrated at the corticomedullary junction and within the renal medulla.

**Microscopic Pathology:**
*   **Tubular Changes:** Pronounced tubular atrophy is present alongside a characteristic thickening, splitting, and disruption of the tubular basement membrane. 
*   **Interstitial Changes:** Widespread interstitial fibrosis accompanied by a patchy, chronic mononuclear inflammatory infiltrate.
*   **Glomerular Changes:** Glomeruli are initially spared but eventually undergo secondary global glomerulosclerosis as the tubulointerstitial damage progresses.

**Clinical Features**
*   **Early signs (Tubular defect):** The initial defect lies in the concentrating ability of the renal tubules, leading to primary polyuria (excessive urination) and polydipsia (excessive thirst).
*   **Sodium wasting:** Patients frequently exhibit significant renal salt loss.
*   **Growth impairment:** [[Failure to thrive]], growth retardation, and secondary enuresis are common early presentations in children.
*   **Progression:** There is an insidious decline in the glomerular filtration rate, culminating in chronic renal failure and end-stage renal disease usually between 10 and 20 years of age.

**Extra-renal Manifestations (Syndromic Nephronophthisis)**
In approximately 15% of cases, the condition is associated with extra-renal manifestations due to the ubiquitous nature of primary cilia in the body, forming specific syndromes:

| Syndrome | Extra-renal Manifestation |
| :--- | :--- |
| **Senior-Løken syndrome** | [[Retinitis Pigmentosa and Night Blindness\|Retinitis pigmentosa]] (leading to progressive visual impairment/blindness) |
| **Joubert syndrome** | Cerebellar vermis hypoplasia (causing ataxia and developmental delay) |
| **Mainzer-Saldino syndrome**| Cone-shaped epiphyses in the phalanges |

**Mnemonic**
To remember the classic triad of features, use the mnemonic **NPH**:
*   **N** - **N**ephrocystin mutation / **N**ormal-to-small sized kidneys
*   **P** - **P**olyuria and **P**olydipsia (early concentrating defect before renal failure)
*   **H** - **H**yperechoic medulla on ultrasound with cysts at the corticomedullary junction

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
