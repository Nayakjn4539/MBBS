---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 258
---

# Complex I

### Complex I (NADH-CoQ reductase) of the Electron Transport Chain

**Overview and Synonyms**
*   **Names:** Complex I, NADH-CoQ reductase, NADH dehydrogenase complex, NADH-ubiquinone oxidoreductase.
*   **Location:** Embedded within the [[ATP Synthase|inner mitochondrial membrane]].
*   **Primary Role:** It acts as the primary entry point for electrons into the electron transport chain (ETC), accepting them from [[NADH]] and passing them to the mobile electron carrier, [[Coenzyme Q]] (Ubiquinone).

**Structural Components and Cofactors**
*   **Size:** It is the largest and most intricate complex in the ETC, boasting a molecular weight of approximately 850,000 Daltons and comprising over 40 polypeptide subunits (partially encoded by [[mitochondrial DNA]] and nuclear DNA).
*   **Shape:** It possesses a distinct L-shape, with one hydrophobic arm embedded in the inner mitochondrial membrane and a hydrophilic arm extending into the mitochondrial matrix.
*   **Prosthetic Groups / Cofactors:**
    *   **Flavin mononucleotide (FMN):** Acts as the initial electron acceptor from NADH.
    *   **Iron-sulfur clusters (Fe-S):** A sequence of multiple metallic centers (usually 22-24 Iron atoms in 5-8 clusters) that relay electrons sequentially towards Coenzyme Q.

> [!warning] Diagram Alert
> flowchart showing electron transfer from NADH to FMN then to Iron-sulfur clusters and finally to Coenzyme Q with the simultaneous pumping of four protons into the intermembrane space

**Mechanism of Action**
The catalytic process strictly couples electron transfer with proton pumping through the following sequence:
1.  **Electron Entry:** NADH generated from the [[citric acid cycle]], [[glycolysis]] (via shuttles), or [[beta-oxidation]] binds to the matrix arm of Complex I.
2.  **Oxidation of NADH:** NADH transfers two electrons (as a hydride ion) to FMN, producing FMNH2 and releasing $NAD^+$ back into the mitochondrial matrix.
3.  **Electron Relay:** Electrons travel one at a time from $FMNH_2$ through the series of Fe-S clusters. 
4.  **Reduction of CoQ:** The electrons are ultimately transferred to [[Ubiquinone]] (Coenzyme Q), reducing it to Ubiquinol ($QH_2$). The lipid-soluble $QH_2$ then diffuses freely through the membrane to deliver electrons to [[Complex III]].
5.  **Proton Pumping:** The energy released during the energetically favorable flow of electrons is harnessed to pump **4 protons ($H^+$)** from the mitochondrial matrix (N-side) into the intermembrane space (P-side). This builds the electrochemical gradient (proton-motive force) utilized by ATP synthase for [[Oxidative Phosphorylation\|oxidative phosphorylation]].

**Inhibitors of Complex I**
Inhibitors selectively block the transfer of electrons from the Fe-S clusters to Coenzyme Q, thereby halting the electron transport chain at its starting point and significantly impairing ATP synthesis.

| Inhibitor | Nature / Clinical Use |
| :--- | :--- |
| **Rotenone** | Common insecticide and fish poison |
| **Amobarbital (Amytal)** | A barbiturate used as a sedative/hypnotic |
| **Piericidin A** | An antibiotic |
| **[[Chlorpromazine]]** | A tranquilizer |
| **Guanethidine / Alkylguanides** | Antihypertensive agents |

*Mnemonic to easily remember the major Complex I inhibitors:* **"RAP"**
*   **R** - Rotenone
*   **A** - Amobarbital
*   **P** - Piericidin A

**Clinical Correlates (Mitochondrial Diseases)**
Mutations affecting the subunits of Complex I (often within the mitochondrial genome) cause severe metabolic and neurological disorders since tissues with high energy demand (brain, nerves, muscles) are highly dependent on oxidative phosphorylation:
*   **[[Leber Hereditary Optic Neuropathy]] (LHON):** A genetic disease primarily arising from single base changes in mitochondrial genes encoding subunits of Complex I. It impairs the complex's activity and manifests as sudden-onset bilateral blindness/vision loss in early adulthood due to optic nerve degeneration.
*   **MELAS (Mitochondrial Encephalopathy, Lactic Acidosis, and Stroke-like episodes):** Often caused by defects in Complex I (or mitochondrial tRNAs). Presents with seizures, dementia, [[Metabolic Acidosis|lactic acidosis]], myopathy, and strokes.
*   **Leigh's syndrome:** Subacute necrotizing encephalomyelopathy linked to Complex I defects (e.g., NDUFS gene mutation), presenting with severe movement disorders, respiratory failure, and early death.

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
