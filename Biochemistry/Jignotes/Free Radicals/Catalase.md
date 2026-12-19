---
status: pending
tags: []
subject: Biochemistry
topic: Free Radicals
up: 653
---
# Catalase

### Catalase in the Defense Against Free Radicals

Catalase is a crucial intracellular antioxidant enzyme that plays a fundamental role in protecting the body against oxidative stress and [[reactive oxygen species]] (ROS). It serves as a primary defense mechanism by degrading [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$) before it can form highly toxic free radicals.

#### Structure and Classification
* **Enzyme Class:** It belongs to Class I: [[Oxidoreductases]]. 
* **Chemical Nature:** It is a hemoprotein consisting of four heme groups containing iron (Fe).
* **Subcellular Location:** The highest concentration of Catalase is found within [[peroxisomes]]. It is considered the definitive **enzyme marker** for this organelle. It is also prominently found in [[Functions of Blood|leukocytes]] and [[platelets]].

#### Mechanism of Action
Catalase functions as a **preventive antioxidant**. Preventive antioxidants reduce the rate of chain initiation by neutralizing free radical precursors before they can cause cellular damage. 
* It directly catalyzes the decomposition of hydrogen peroxide into water and molecular oxygen. 
* **Biochemical Reaction:** 
  $2H_2O_2 \xrightarrow{Catalase} 2H_2O + O_2$

> [!warning] Diagram Alert
> Flowchart showing Superoxide Dismutase converting superoxide to hydrogen peroxide, followed by Catalase converting hydrogen peroxide to water and oxygen

#### Role in the Antioxidant System
The body's enzymatic antioxidant system works in a coordinated, sequential manner:
1. **Step 1:** [[Superoxide dismutase]] (SOD) acts on the superoxide free radical ($O_2^{\bullet-}$), converting it to hydrogen peroxide ($H_2O_2$).
2. **Step 2:** While $H_2O_2$ is not a free radical itself, it is a potent precursor that can generate the extremely toxic hydroxyl radical ($OH^{\bullet}$) via the Fenton reaction. 
3. **Step 3:** Catalase (along with glutathione peroxidase) steps in to rapidly metabolize and safely eliminate the $H_2O_2$.

#### Enzyme Kinetics: Catalase vs. Glutathione Peroxidase
Both enzymes destroy $H_2O_2$, but they operate under different physiological conditions based on their kinetic properties.

| Feature | Catalase | Glutathione Peroxidase |
| :--- | :--- | :--- |
| **Affinity ($K_m$)** | **High $K_m$** (Low affinity for $H_2O_2$) | **Low $K_m$** (High affinity for $H_2O_2$) |
| **Operational State** | Becomes highly active when $H_2O_2$ concentrations are *very high* (e.g., during intense oxidative stress or respiratory burst). | Operates continuously to scavenge *small, physiological amounts* of $H_2O_2$. |
| **Cofactor / Requirement** | Contains Iron (Heme iron) | Contains [[Selenium]]; requires reduced [[glutathione]] (GSH) to function. |
| **Primary Location** | Peroxisomes | [[Cytosol]] and mitochondria |

#### Clinical and Biochemical Significance
* **Respiratory Burst:** During [[Phagocytosis|phagocytosis]], [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]] generate massive amounts of ROS (like $H_2O_2$) to kill bacteria. Catalase protects the host's own cellular structures (like leukocytes) from being destroyed by the excess hydrogen peroxide they produce.
* **Protection from [[Lipid Peroxidation]]:** By destroying $H_2O_2$, it prevents the formation of hydroxyl radicals, thereby blocking the initiation phase of lipid peroxidation which would otherwise severely damage cell membranes.
* **Reperfusion Injury:** Following myocardial ischemia, the reintroduction of oxygen leads to a surge in free radicals. While therapeutic use of Catalase has been tested to minimize this tissue damage, naturally occurring tissue levels of the enzyme are vital for minimizing infarct size.

#### Mnemonic for Catalase Location and Function
**CATs Purr**
* **CAT**alase is heavily concentrated in **P**eroxisomes.
* It cleans up the "Purr-oxides" (peroxides).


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
