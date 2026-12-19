---
status: pending
tags: []
subject: Biochemistry
topic: Cell
up: 31
---
# Mitochondria

Mitochondria are universally recognized as the **"Powerhouse of the Cell"**, responsible for producing more than 90% of cellular ATP. They are spherical, oval, or rod-like organelles, typically measuring 0.5–1 µm in diameter and up to 7 µm in length. 

*Key Features:*
* **Absence in specific cells:** They are present in almost all eukaryotic cells but are notably absent in mature **[[Red Cells|Erythrocytes]]** (RBCs).
* **High energy demand adaptations:** The tail of **spermatozoa** is densely packed with mitochondria to provide the massive energy required for motility.
* **Evolutionary origin:** According to the endosymbiotic theory, mitochondria were ancient parasitic bacteria that entered early multicellular organisms. This evolved into a perfect symbiosis where the host provided protection, and the "parasite" provided massive amounts of energy.

---

**Structure of Mitochondria**
Mitochondria are enclosed by a double-membrane envelope, which compartmentalizes the organelle and allows for specific metabolic gradients. 

> [!warning] Diagram Alert
> Structure of a mitochondrion showing the outer membrane, inner membrane with cristae, intermembrane space, and the matrix

**1. Outer Mitochondrial Membrane**
* Smooth in appearance and freely permeable to most ions and metabolites.
* Contains pore-forming proteins called **Porins** (voltage-dependent anion channels or VDAC), allowing molecules to pass easily.
* *Important Enzymes:* **Monoamine oxidase**, **Acyl CoA synthetase**, and **[[Phospholipases|Phospholipase A2]]**.

**2. Inner Mitochondrial Membrane**
* Highly convoluted to form intricate folds called **Cristae**, which vastly increase the surface area available for energy production.
* Highly impermeable to almost all ions and polar molecules; molecular transport strictly requires specific translocators/shuttles (e.g., **Malate-Aspartate shuttle**, **Carnitine shuttle**).
* *Important Components:* 
  * Enzymes of the **[[Electron Transport Chain]] (ETC)**.
  * **[[ATP Synthase]]** (F0-F1 complex) attached by stalks, responsible for driving ATP generation.
  * Mitochondrial **[[Cytochrome P450]]** system, which is involved in **[[steroidogenesis]]**.

**3. [[Mitochondria|Intermembrane Space]]**
* The fluid-filled space located between the outer and inner membranes.
* *Important Enzymes:* **Adenylate kinase** and **[[Creatine kinase]]**.

**4. Mitochondrial Matrix (Mitosol)**
* The internal fluid-filled cavity enclosed by the inner membrane, containing metabolic enzymes, mitochondrial DNA, and ribosomes.

---

**Metabolic Functions of Mitochondria**
The mitochondria are central metabolic hubs for both energy generation (catabolism) and biosynthesis (anabolism).
*Pathways occurring exclusively or partially in the mitochondria include:*
* **[[Citric Acid Cycle|TCA cycle]]** (Citric Acid Cycle / Krebs cycle) - entirely mitochondrial.
* **[[Beta-oxidation of fatty acids]]**.
* **Ketone body synthesis** (Ketogenesis) - exclusively takes place in liver mitochondria.
* **[[Oxidative phosphorylation]]** and **Electron Transport Chain**.
* **[[Urea Cycle]]** (first two steps: Carbamoyl phosphate synthetase I and Ornithine transcarbamoylase).
* **[[Heme synthesis]]** (first step and the last three steps).
* **[[Gluconeogenesis]]** (Pyruvate carboxylase reaction).
* **Pyrimidine synthesis** (Dihydroorotate dehydrogenase).

*Mnemonic to remember the major pathways occurring in BOTH mitochondria and cytoplasm:* **HUG**
* **H**eme synthesis
* **U**rea cycle
* **G**luconeogenesis

---

**Mitochondrial DNA (mtDNA) & Inheritance**
* **Circular DNA:** Mitochondria contain their own specific, circular DNA (mtDNA) that functions independently of nuclear DNA.
* **Independent Protein Synthesis:** They possess their own unique ribosomes (which are structurally different from cellular ribosomes) and synthesize a few of the crucial polypeptides involved in oxidative phosphorylation.
* **Antibiotic Susceptibility:** Because mitochondrial ribosomes strongly resemble bacterial ribosomes, certain antibiotics that inhibit bacterial protein synthesis can inadvertently suppress mitochondrial protein biosynthesis.
* **Maternal Inheritance**: During fertilization, the sperm contributes no mitochondria to the ovum. Therefore, all mitochondrial DNA is inherited exclusively through the maternal lineage.

---

**Role in Apoptosis (Programmed Cell Death)**
Mitochondria are central to initiating the intrinsic pathway of **[[Apoptosis]]**.
1. In response to extreme cellular stress (e.g., oxidative stress, DNA damage), the **Mitochondrial Permeability Transition Pore (MPTP)** opens.
2. This disruption of the membrane allows **[[Cytochrome c]]**, a peripheral membrane protein, to escape from the intermembrane space into the cytosol.
3. Once in the cytosol, Cytochrome c binds with **Apaf-1** (apoptosis protease activating factor-1) to form a complex known as the **Apoptosome**.
4. The apoptosome activates initiator **Caspases** (like Caspase-9), setting off an activation cascade that culminates in cell death.

---

**Role in Thermogenesis**
In **Brown adipose tissue**, which is abundant in newborns and hibernating animals, electron transfer is deliberately uncoupled from ATP synthesis. This uncoupling is mediated by a specific uncoupling protein called **Thermogenin (UCP1)**. As a result, the energy generated from fuel oxidation is dissipated as heat instead of forming ATP, playing a vital role in maintaining body temperature (non-shivering thermogenesis).

---

**Clinical Significance and Mitochondrial Diseases**
Mitochondrial diseases typically show maternal inheritance and predominantly affect tissues with the highest energy demands, such as the brain, skeletal muscle, and eyes. Due to varying proportions of mutant and normal mtDNA (heteroplasmy), symptom severity can range wildly from mild to severe.
* **Luft's Disease**: Recognized as the first described mitochondrial disorder. Characterized by a severe defect in the mechanism controlling mitochondrial oxygen utilization. Patients present with severe hypermetabolism, excessive perspiration, and heat intolerance without an increase in body weight.
* **[[Mitochondrial DNA|Leber's Hereditary Optic Neuropathy]] (LHON)**: Caused by a point mutation in NADH Coenzyme Q reductase (Complex I of the ETC). Manifests predominantly as rapid, progressive blindness in young adult males.
* **MELAS**: Stands for Mitochondrial Encephalomyopathy, Lactic Acidosis, and Stroke-like episodes.
* **MERRF**: Stands for Myoclonic Epilepsy with Ragged Red Fibers. Typically caused by point mutations in the mitochondrial tRNA genes.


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
