---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 31
---

# Mechanism of Drug Action - Transporters

Membrane transporters are critical macromolecules that regulate the influx of essential nutrients and ions, as well as the efflux of cellular waste, xenobiotics, and drugs. While many transporters influence [[Nicotine#Pharmacokinetics|pharmacokinetics]] (absorption, distribution, excretion), a highly significant subset serves as direct drug targets to mediate pharmacodynamic effects. 

When drugs target transporters, they generally lack the ability to impart new functions; instead, they modify the ongoing physiological rate of transport by acting as inhibitors, blockers, or false substrates.

#### Classification of Transporters
There are two major superfamilies of membrane transport proteins relevant to medical [[Principal Cells#Pharmacology|pharmacology]]:
1. **Solute Carrier (SLC) Superfamily**: Mediate [[facilitated diffusion]] and [[secondary active transport]] (driven by ion gradients). Many pharmacodynamic targets (e.g., neurotransmitter reuptake pumps) belong to this family.
2. **ATP-Binding Cassette (ABC) Superfamily**: Mediate [[primary active transport]] requiring direct ATP hydrolysis. These are mostly involved in drug efflux (e.g., P-glycoprotein) and multidrug resistance.

> [!warning] Diagram Alert
> Cross-section of a cell membrane comparing the structure and functional direction (efflux vs. influx) of SLC transporters (using ion gradients) and ABC transporters (using ATP hydrolysis) with examples of drug binding sites.

---

#### Major Pharmacodynamic Targets (System-Wise)

##### 1. Neurotransmitter Transporters (CNS & Autonomic Nervous System)
Reuptake transporters are essential for terminating synaptic transmission. Inhibiting these transporters increases the concentration of the [[Neurotransmitter Exocytosis|neurotransmitter]] in the [[synaptic cleft]], prolonging its action.
*   **Serotonin Transporter (SERT)**: Selectively blocked by [[Selective Serotonin Reuptake Inhibitors]] (SSRIs) like [[fluoxetine]] and [[paroxetine]], leading to elevated [[serotonin]] levels (used in major depressive disorder).
*   **Norepinephrine Transporter (NET)**: Blocked by Serotonin-Norepinephrine Reuptake Inhibitors (SNRIs) and Antidepressant Drugs (Antidepressant Drugs), increasing [[norepinephrine]] in the synapse.
*   **Dopamine Transporter (DAT)**: Targeted by psychostimulants. [[Cocaine]] acts as a potent DAT inhibitor, while amphetamines act as false substrates that reverse the direction of the transporter to forcefully extrude [[Dopamine Precursor - Levodopa|dopamine]].
*   **Vesicular Monoamine Transporter 2 (VMAT2)**: Located on intracellular synaptic vesicles. Inhibited by reserpine (causing catecholamine depletion) and tetrabenazine (used in [[Huntington's disease]]).

##### 2. Renal Transporters (Kidney)
Several [[Classification and mechanism of action of diuretics|diuretics]] and antidiabetic drugs exert their primary pharmacodynamic effect by blocking ion cotransporters and solute carriers in the renal tubules.
*   **Na+-K+-2Cl- Cotransporter (NKCC2)**: Located in the thick ascending limb of the [[loop of Henle]]. Inhibited by [[loop diuretics]] (e.g., [[furosemide]], [[bumetanide]]), preventing sodium and chloride reabsorption.
*   **Na+-Cl- Cotransporter (NCC)**: Located in the [[distal convoluted tubule]]. Targeted by [[thiazide diuretics]] (e.g., [[hydrochlorothiazide]]).
*   **Epithelial Sodium Channel (ENaC)**: Located in the [[collecting duct]]. Blocked by [[potassium-sparing diuretics]] (e.g., amiloride, triamterene).
*   **Sodium-Glucose Co-transporter 2 (SGLT2)**: Located in the [[proximal convoluted tubule]]. Inhibited by gliflozins (e.g., canagliflozin, dapagliflozin), causing [[glycosuria]] and lowering [[Blood glucose homeostasis|blood glucose]] in [[Type 2 Diabetes Mellitus]].

##### 3. Ion Pumps / ATPases (Cardiovascular & Gastrointestinal)
ATPases are active membrane pumps that move ions against steep electrochemical gradients. 
*   **Na+/K+-ATPase**: The primary target of cardiac glycosides (e.g., [[digoxin]]). Inhibition leads to increased intracellular sodium, which indirectly inhibits the Na+/Ca2+ exchanger (NCX), raising intracellular calcium and increasing myocardial contractility (positive inotropic effect).
*   **H+/K+-ATPase (Proton Pump)**: Located on the apical membrane of gastric parietal cells. Irreversibly inhibited by [[proton pump inhibitors]] (PPIs like [[omeprazole]], [[pantoprazole]]), which drastically reduces gastric acid secretion.

---

#### Summary Table: Drugs Acting via Transporters

| Drug Class / Specific Drug | Target Transporter | Clinical Application |
| :--- | :--- | :--- |
| **Fluoxetine** (SSRIs) | SERT | Depression, Anxiety disorders |
| **Cocaine** / **Methylphenidate** | DAT / NET | Local anesthesia (cocaine), [[Attention Deficit Hyperactivity Disorder\|ADHD]] (methylphenidate) |
| **Reserpine** | VMAT2 | Formerly used for [[Systemic hypertension\|hypertension]], psychosis |
| **Furosemide** | NKCC2 | [[Hemodynamic Pulmonary Edema\|Pulmonary edema]], Congestive heart failure |
| **Canagliflozin** | SGLT2 | Type 2 Diabetes Mellitus |
| **Digoxin** | Na+/K+-ATPase | [[Heart failure]], [[Atrial fibrillation]] |
| **Omeprazole** | H+/K+-ATPase | [[Peptic ulcer disease]], [[Gastro-oesophageal reflux Disease\|GERD]] |
| **Probenecid** | Organic Anion Transporter (OAT) | [[Gout and Hyperuricemia\|Gout]] (promotes uric acid excretion) |

---

#### 🧠 Helpful Mnemonics

**For Key Renal Transporters & Diuretics:**
*   **L**oops **L**ose Calcium $\rightarrow$ act on **NKCC2** (Loop of Henle)
*   **T**hiazides **T**ake in (conserve) Calcium $\rightarrow$ act on **NCC** (Distal Convoluted Tubule)

**For Drugs Targeting Pumps (ATPases):**
**"HO-ND"**
*   **H**+ Pump $\rightarrow$ **O**meprazole
*   **N**a+ Pump $\rightarrow$ **D**igoxin

**For Neurotransmitter Transporter Blockers:**
**"SND" (Send)**
*   **S**ERT $\rightarrow$ Blocked by SSRIs
*   **N**ET $\rightarrow$ Blocked by TCAs/SNRIs
*   **D**AT $\rightarrow$ Blocked by Cocaine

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
