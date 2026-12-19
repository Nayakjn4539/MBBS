---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 273
---
# Inhibitors of the electron transport chain

### Overview of Electron Transport Chain Inhibitors

The Electron Transport Chain (ETC) and [[Oxidative Phosphorylation]] represent the final common pathway for cellular respiration, generating the majority of [[Adenosine Triphosphate|ATP]] in the body. Agents that interfere with this process generally fall into four major categories based on their mechanism of action:
1.  **Inhibitors of Electron Transfer** (Site-specific inhibitors)
2.  **Inhibitors of Oxidative Phosphorylation** 
3.  **Uncouplers of Oxidative Phosphorylation**
4.  **Ionophores**

> [!warning] Diagram Alert
> Flowchart illustrating the five complexes of the electron transport chain in the inner mitochondrial membrane, showing the specific sites where major inhibitors like Rotenone, Malonate, Antimycin A, Cyanide, and Oligomycin block the flow of electrons or protons.

---

### 1. Inhibitors of Electron Transfer (Site-Specific Inhibitors)
These compounds bind to specific multi-protein complexes within the [[ATP Synthase|inner mitochondrial membrane]] and block the flow of electrons through the chain, preventing the reduction of oxygen to water and subsequently halting ATP synthesis. 

| Target Site | Inhibitor | Mechanism/Notes |
| :--- | :--- | :--- |
| **Complex I**<br>(*NADH-CoQ reductase*) | **Rotenone** | Common fish poison and insecticide. |
| | **Amobarbital** / **Amytal** | A barbiturate sedative. |
| | **Piericidin A** | An antibiotic that competes with [[Coenzyme Q]]. |
| | **[[Chlorpromazine]]** & **Guanethidine** | Tranquilizers and hypotensive agents (Alkylguanides). |
| **Complex II**<br>(*Succinate-CoQ reductase*) | **Malonate** | Acts as a competitive inhibitor of Succinate dehydrogenase. |
| | **Carboxin** | Specifically inhibits electron transfer at Complex II. |
| | **TTFA** | Trienoyl Tri Fluoro Acetone; acts as an iron-chelating agent (Fe2+). |
| **Complex III**<br>(*CoQ-cytochrome C reductase*) | **Antimycin A** | An antibiotic that blocks electron transfer from cytochrome b to c1. |
| | **[[Dimercaprol]]** (**BAL**) | British Anti-Lewisite; historically used as an antidote for war gases. |
| | **Phenformin** | A hypoglycemic drug. |
| | **Naphthoquinone** | Blocks electron transport at Complex III. |
| **Complex IV**<br>(*Cytochrome C oxidase*) | **[[Cyanide Poisoning\|Cyanide]]** (CN⁻) | Binds to Fe3+ in cytochrome oxidase, completely arresting cellular respiration. |
| | **[[Carbon Monoxide]]** (CO) | Binds tightly to the active site, preventing oxygen utilization. |
| | **Hydrogen sulfide** (H2S) | Potent toxic gas inhibiting Complex IV. |
| | **Sodium Azide** | Functions similarly to cyanide and CO. |

> **Mnemonic for Site-Specific Inhibitors:**
> **R**ats **M**ight **A**ct **C**razy **O**ccasionally
> * **R**otenone (Complex **I**)
> * **M**alonate (Complex **II**)
> * **A**ntimycin A (Complex **III**)
> * **C**yanide / **C**O / **C**omplex IV (Complex **IV**)
> * **O**ligomycin (Complex **V** / ATP Synthase)

#### Clinical Correlation: [[Cyanide Poisoning]]
Cyanide binds irreversibly to the ferric ion (Fe3+) of cytochrome a3 in Complex IV, entirely blocking the transport of electrons to oxygen and causing rapid death via tissue anoxia (especially in the brain and heart). 
*   **Presentation:** Lactic acidosis (due to a forced shift to anaerobic metabolism), rapid loss of consciousness, and seizures.
*   **Treatment Strategy:** The goal is to safely pull cyanide away from Complex IV. Administration of **Amyl nitrite** or **Sodium nitrite** converts normal hemoglobin to methemoglobin (Fe3+). Methemoglobin has a high affinity for cyanide, pulling it from the tissues into the blood. Following this, **Sodium thiosulfate** is given to convert the cyanide into non-toxic thiocyanate, which is safely excreted in the urine.

---

### 2. Inhibitors of Oxidative Phosphorylation
These agents do not directly block the electron flow initially; rather, they inhibit the actual synthesis of ATP. Since electron transport and phosphorylation are tightly coupled, inhibiting ATP synthesis eventually halts the entire electron transport chain.

*   **Oligomycin:** An antibiotic that binds to the **F0 stalk** of ATP Synthase (Complex V). It completely blocks the flow of protons (H+) through the enzyme, arresting both phosphorylation and oxidation.
*   **Venturicidin:** Also targets and inhibits the F0 component of ATP Synthase.
*   **Aurovertin:** Targets and inhibits the **F1 head** component of ATP Synthase.
*   **Atractyloside:** Specifically inhibits the Adenine nucleotide translocase (ADP/ATP transporter), preventing the transport of ADP into the mitochondrial matrix and ATP out to the cytosol.

---

### 3. Uncouplers of Oxidative Phosphorylation
Uncouplers are highly lipophilic molecules that insert into the inner mitochondrial membrane and increase its permeability to protons. They effectively "short-circuit" the system by allowing protons to leak back into the matrix without passing through ATP Synthase. 
*   **Result:** Oxidation of substrates continues at a rapid, uncontrolled rate, but no ATP is synthesized. The electrochemical energy gradient is lost and dissipated entirely as **heat**.

**Chemical Uncouplers:**
*   **2,4-Dinitrophenol (DNP):** Historically used as a weight-loss agent but discontinued due to fatal [[hyperthermia]].
*   **Dinitrocresol**.
*   **FCCP** (Fluoro Carbonyl Cyanide Phenylhydrazine).
*   **[[Aspirin#Aspirin|Aspirin]] (Salicylates):** In highly toxic doses, salicylates can uncouple oxidative phosphorylation, explaining the severe hyperthermia often seen in aspirin overdose.

**Physiological Uncouplers:**
*   **Thermogenin (Uncoupling Protein 1 / UCP-1):** Found naturally in the Brown adipose tissue of mammals and human infants. It deliberately uncouples the ETC to generate body heat, a process known as [[nonshivering thermogenesis]].
*   **[[Thyroxine]]:** High levels can increase membrane permeability to protons.
*   **Long-chain [[free fatty acids]]**.
*   **Unconjugated [[Bilirubin]]** (in toxic amounts).

---

### 4. Ionophores
Ionophores are lipid-soluble molecules that can act as mobile carriers or channel formers across the inner mitochondrial membrane, disrupting the precise ion gradients necessary for ATP production.
*   **Valinomycin:** Specifically facilitates the transport of potassium (K+) ions across the membrane.
*   **Gramicidin:** Forms a pore that allows monovalent cations (like H+, Na+, K+) to pass through freely, abolishing the proton-motive force.
*   **Nigericin:** Acts as an antiporter, exchanging K+ for H+ across the membrane.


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
