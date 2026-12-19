---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 275
---
### Uncouplers of Oxidative Phosphorylation

Uncouplers are chemical substances or physiological proteins that dissociate oxidation from phosphorylation in the [[mitochondria]]. They allow the Electron Transport Chain to function at a rapid rate but prevent the synthesis of [[Adenosine Triphosphate|ATP]].

#### Mechanism of Action
*   Normally, the Electron Transport Chain pumps protons ($H^+$) from the mitochondrial matrix into the [[ATP Synthase|intermembrane space]], creating an electrochemical gradient (proton motive force).
*   Uncouplers are highly lipophilic molecules that easily diffuse through the inner mitochondrial membrane. 
*   They bind $H^+$ ions and transport them back into the mitochondrial matrix, bypassing the ATP synthase enzyme complex.
*   Because the proton gradient is continuously dissipated, [[Oxidative Phosphorylation|oxidative phosphorylation]] stops, but electron transport and oxygen consumption continue at an accelerated rate.
*   The energy normally captured as ATP is instead dissipated as **heat**.

#### Classification of Uncouplers

**1. Chemical (Synthetic) Uncouplers**
*   **2,4-Dinitrophenol (DNP):** A highly potent uncoupler. Historically used as a weight-loss drug but discontinued due to severe, fatal [[hyperthermia]]. 
*   **Dinitrocresol:** Similar mechanism to DNP.
*   **FCCP (Fluoro Carbonyl Cyanide Phenylhydrazine):** Extremely potent synthetic uncoupler used in research; 100 times more active than DNP.
*   **Dicumarol:** Primarily an anticoagulant, but acts as an uncoupler at higher doses.
*   **High-dose Aspirin (Salicylates):** In toxic doses, salicylates uncouple oxidative phosphorylation, leading to hyperthermia, increased oxygen consumption, and [[metabolic acidosis]].

**2. Physiological Uncouplers**
These are naturally occurring substances within the body that modulate heat production.
*   **Thermogenin (Uncoupling Protein 1 / UCP-1):** A natural protein channel found in the inner mitochondrial membrane of [[Nonshivering Thermogenesis|brown adipose tissue]]. It plays a critical role in non-shivering thermogenesis, especially important for protecting newborns and hibernating animals from cold. 
*   **[[Thyroxine]]:** At excessively high physiological doses (e.g., in [[thyrotoxicosis]]), it acts as an uncoupler, contributing to the heat intolerance and weight loss seen in these patients.
*   **Long-chain free fatty acids:** Can naturally uncouple oxidative phosphorylation in certain metabolic states.
*   **Unconjugated bilirubin:** In high concentrations (as seen in severe [[neonatal jaundice]]), it can uncouple mitochondria, contributing to neurotoxicity ([[Pre-Hepatic Jaundice|Kernicterus]]).

**3. Ionophores (Channel Formers)**
Ionophores are lipid-soluble molecules (often antibiotics) that create artificial ion channels in the membrane, destroying the proton gradient or other specific ionic gradients.
*   **Valinomycin:** Specifically transports potassium ions ($K^+$) across the membrane, disrupting the electrochemical potential.
*   **Gramicidin:** Forms a channel allowing the leakage of cations, destroying the proton gradient.
*   **Nigericin:** Acts as an antiporter, exchanging $K^+$ for $H^+$.

> [!warning] Diagram Alert
> flowchart showing electron transport chain complexes across the inner mitochondrial membrane with specific binding sites of inhibitors and the bypassing mechanism of uncouplers

---

### Inhibitors of the Electron Transport Chain (ETC)

Unlike uncouplers that allow electron flow but halt ATP synthesis, ETC inhibitors bind to specific complexes in the respiratory chain and completely block the transfer of electrons. This halts both oxygen consumption and ATP synthesis.

| Target Site | Name of Inhibitors | Mechanism / Clinical Notes |
| :--- | :--- | :--- |
| **Complex I** <br>(NADH-CoQ reductase) | **Rotenone** <br>**Amobarbital** (Amytal) <br>**Piericidin A** <br>**Guanethidine** | Block electron transfer from Fe-S clusters to [[Coenzyme Q]]. <br>*Note: Rotenone is commonly used as a fish poison and insecticide.* |
| **Complex II** <br>(Succinate-Q reductase) | **Malonate** <br>**Carboxin** <br>**TTFA** | **Malonate** acts as a competitive inhibitor of succinate dehydrogenase. It is a structural analog of succinate. |
| **Complex III** <br>(CoQ-Cytochrome C reductase) | **Antimycin A** <br>**[[Dimercaprol]]** (British Anti-Lewisite / BAL) <br>**Phenformin** | Block the transfer of electrons from Cytochrome b to Cytochrome c1. |
| **Complex IV** <br>(Cytochrome C oxidase) | **[[Cyanide Poisoning\|Cyanide]]** ($CN^-$) <br>**[[Carbon monoxide]]** (CO) <br>**Hydrogen sulfide** ($H_2S$) <br>**Sodium azide** ($NaN_3$) | Bind tightly to the ferric iron ($Fe^{3+}$) or [[Iron\|ferrous iron]] ($Fe^{2+}$) in Cytochrome a3, preventing the final transfer of electrons to molecular oxygen. <br>*Note: Causes immediate tissue asphyxia and rapid death.* |
| **Complex V** <br>(ATP Synthase) | **Oligomycin** <br>**Venturicidin** <br>**Aurovertin** | **Oligomycin** and **Venturicidin** bind to the $F_0$ subcomplex, blocking the proton channel. **Aurovertin** binds to the $F_1$ subcomplex, inhibiting catalytic activity. |
| **ATP-ADP Translocase** | **Atractyloside** | Inhibits the transport of [[Adenosine Diphosphate\|ADP]] into the mitochondria and ATP out of the mitochondria, indirectly halting oxidative phosphorylation. |

#### Mnemonic for ETC Inhibitors
To remember the major inhibitors corresponding to Complex I, II, III, IV, and V, use the following mnemonic:

> **R**ats **M**ake **A**wful **C**heese **O**melets
> 
> *   **R**ats = **Rotenone** (Complex I)
> *   **M**ake = **Malonate** (Complex II)
> *   **A**wful = **Antimycin A** (Complex III)
> *   **C**heese = **Cyanide** / **Carbon Monoxide** (Complex IV)
> *   **O**melets = **Oligomycin** (Complex V)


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
