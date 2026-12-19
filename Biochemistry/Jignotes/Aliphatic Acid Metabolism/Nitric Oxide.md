---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 498
---

# Nitric Oxide

### NITRIC OXIDE (NO)

**Nitric oxide (NO)** is an uncharged, highly reactive gaseous free radical with an unpaired electron. It acts as a critical biological messenger in the body, functioning as a vasodilator (historically known as Endothelium-Derived Relaxing Factor or EDRF), a [[Neurotransmitter Exocytosis|neurotransmitter]], and a mediator of immune response. It has an extremely short half-life of approximately 0.1 to 5 seconds. 

#### Biosynthesis of Nitric Oxide
NO is synthesized from the amino acid **[[Arginine]]**.
*   **Enzyme:** **Nitric oxide synthase** (NOS). This is a complex cytosolic enzyme that catalyzes a five-electron oxidation of the amidine nitrogen of Arginine.
*   **Intermediate:** **L-hydroxyarginine** is formed as a tightly enzyme-bound intermediate.
*   **Products:** **Nitric oxide** and **Citrulline**.

> [!warning] Diagram Alert
> Flowchart detailing the biosynthesis of Nitric Oxide showing the conversion of Arginine to Citrulline and Nitric Oxide via Nitric Oxide Synthase, highlighting the intermediate L-hydroxyarginine and all five required cofactors.

**Cofactors Required for NOS Activity**
The enzyme Nitric oxide synthase requires **five redox cofactors** to function:
1.  **[[NADPH]]**
2.  **FAD** (Flavin adenine dinucleotide)
3.  **FMN** (Flavin mononucleotide)
4.  **[[Heme]]**
5.  **Tetrahydrobiopterin** (BH4)

> *Mnemonic to remember the 5 cofactors of NOS:* 
> **N**ever **F**orget **F**ive **H**elpful **T**hings 
> (**N**ADPH, **F**AD, **F**MN, **H**eme, **T**etrahydrobiopterin)

#### Isoforms of Nitric Oxide Synthase (NOS)
There are three major isoforms of NOS, distributed in different tissues and carrying out specialized functions:

| Isoform | Name / Location | Characteristics & Activation | Physiological Role | Pathology associated with deficiency/excess |
| :--- | :--- | :--- | :--- | :--- |
| **nNOS (NOS I)** | **Neuronal NOS** (Central & Peripheral Neurons, [[Cerebellum]]) | *Constitutive* <br> Activated by elevated **[[Calcium]] (Ca2+)** | Functions as a neurotransmitter. | Deficiency linked to [[Pyloric stenosis]] and aggressive sexual behavior. |
| **iNOS (NOS II)** | **Inducible NOS** ([[Macrophages]]) | *Inducible* <br> **Ca2+ independent** | Mediates bactericidal actions and antimicrobial activity. | Overproduction caused by [[Mechanisms of Bacterial Injury#Endotoxins\|endotoxins]] leads to profound hypotension in **[[Septic shock]]**. |
| **eNOS (NOS III)** | **Endothelial NOS** (Endothelial cells, Myocardium, [[Platelets]]) | *Constitutive* <br> Activated by elevated **Calcium (Ca2+)** | Constantly produced for arterial relaxation and inhibiting [[Platelets\|platelet aggregation]]. | Mutation/deficiency leads to elevated mean blood pressure / [[Cardiovascular Diseases\|Hypertension]]. |

#### Mechanism of Action
Nitric oxide produces its effects primarily by activating an intracellular signaling cascade. 
1. NO diffuses freely into the target cell.
2. It binds to the heme group of the cytosolic enzyme **Guanylate cyclase**, activating it.
3. Activated Guanylate cyclase converts **GTP** into **cyclic GMP** (cGMP).
4. cyclic GMP acts as a second messenger, activating **Protein kinase G**, which ultimately leads to smooth muscle relaxation (vasodilation) and other physiological effects.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of Nitric Oxide: NO diffusion into smooth muscle cell -> Activation of Guanylate Cyclase -> Conversion of GTP to cGMP -> Activation of Protein Kinase G -> Smooth Muscle Relaxation.

#### Clinical and Therapeutic Applications

*   **[[Angina Pectoris]] & Hypertensive Emergencies:** 
    *   Drugs like **Nitroglycerin** (glyceryl trinitrate) and **Nitroprusside** are utilized. 
    *   Nitroglycerin requires [[glutathione]] to produce NO, while nitroprusside can directly release NO. 
    *   They act as potent systemic and coronary vasodilators. *Note: Prolonged or toxic doses of nitroprusside can cause life-threatening **[[cyanide poisoning]]**.*
*   **[[Pulmonary Hypertension]]:** 
    *   Inhalation of NO gas is highly effective because it acts as a selective pulmonary vasodilator without causing systemic hypotension.
*   **[[Erectile Dysfunction]] (Impotence):** 
    *   NO relaxes the smooth muscle of the corpus cavernosum, increasing blood flow and facilitating erection. 
    *   Drugs like **Sildenafil citrate** (Viagra) selectively inhibit **Phosphodiesterase type 5 (PDE-5)**. This prevents the breakdown/hydrolysis of cyclic GMP, thereby sustaining the erection.
*   **[[Atherosclerosis]] & [[Thrombosis]]:** 
    *   Normal eNOS function maintains a healthy [[Mechanisms maintining Fluidity of Blood|endothelium]] by inhibiting platelet adhesion and activation. Endothelial dysfunction reduces NO, contributing to atherogenesis.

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
