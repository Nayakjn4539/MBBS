---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 761
---
# Pirenzepine

**Overview**
Pirenzepine is an antimuscarinic agent historically used in the management of [[peptic ulcer disease]]. It is a tricyclic drug structurally similar to the antidepressant [[imipramine]]. It is primarily notable for its high selectivity towards the M1 muscarinic receptor. 

> [!warning] Diagram Alert
> Mechanism of action showing Pirenzepine selectively blocking M1 receptors on the parasympathetic ganglia of the enteric nervous system, leading to decreased vagal stimulation of parietal cells

### **Mechanism of Action**
*   **Selective Receptor Blockade:** It acts as a highly selective competitive antagonist at M1 muscarinic receptors.
*   **Site of Action:** The primary site of action is on the intramural plexuses and ganglionic cells within the [[enteric nervous system]] of the stomach, rather than a direct action on the [[parietal cells]] themselves.
*   **Effect:** By blocking these receptors, it decreases the vagal stimulation that leads to gastric acid secretion. 
*   **Sparing Effect:** Because of its high selectivity for M1, it largely spares M2 receptors (found in the [[heart]]) and M3 receptors (found in smooth muscles and secretory glands).

### **Clinical Status and Therapeutic Uses**
*   **Efficacy:** At therapeutic doses (100–150 mg/day), its ulcer-healing rates were comparable to early [[H2 receptor antagonists]] like [[cimetidine]] and [[ranitidine]]. 
*   **Current Status:** It has been rendered largely redundant and is rarely prescribed today. It has been entirely overshadowed by superior, more efficacious, and faster-acting drug classes such as [[Proton Pump Inhibitors]] and modern H2 blockers. It is not currently utilized in the U.S., though a related analogue, telenzepine, shares a similar profile with higher potency.

### **Pharmacokinetics**
*   **CNS Penetration:** Pirenzepine is a hydrophilic molecule with very limited penetration across the Blood-Brain Barrier.
*   **Central Effects:** Because it does not cross into the brain easily, central muscarinic disturbances are rarely seen at therapeutic doses.

### **Adverse Effects**
Because of its targeted M1 selectivity, pirenzepine has a much safer side-effect profile compared to non-selective atropinic drugs.
*   **Low Incidence Side Effects:** Typical anticholinergic side effects are rare and usually mild. These include:
    *   [[Xerostomia]] (dry mouth)
    *   Blurred vision
    *   [[Constipation]]
    *   [[Urinary retention]]
    *   [[Tachycardia]]
*   **CNS Effects:** Due to poor CNS penetration, central disturbances (like confusion or sedation) are rarely observed.
*   **Tolerance:** The drug is generally well tolerated, with severe side effects necessitating drug withdrawal in less than 1% of patients.

### **Comparison: Pirenzepine vs. Non-Selective Anticholinergics**

| Feature | Pirenzepine | Non-selective Anticholinergic Agents (e.g., [[Atropine]]) |
| :--- | :--- | :--- |
| **Receptor Affinity** | Selective for M1 muscarinic receptors | Blocks M1, M2, and M3 non-selectively |
| **Gastric Acid Inhibition** | Effective at therapeutic doses without major side effects | Requires doses that cause severe, intolerable side effects |
| **Cardiac Effects** | Minimal (spares M2 receptors) | Causes significant tachycardia |
| **Systemic Side Effects**| Mild (low incidence of dry mouth/blurred vision) | High (severe dry mouth, urinary retention, blurred vision) |

### **Mnemonic for Pirenzepine**
To easily remember the specific features of this drug, remember **PIREN**:
*   **P** - **P**eptic ulcer treatment (historical)
*   **I** - **I**ntramural plexus target (ganglionic cells)
*   **R** - **R**edundant today (replaced by Proton Pump Inhibitors)
*   **E** - **E**xcludes M2 and M3 (highly selective for M1)
*   **N** - **N**o CNS penetration (hydrophilic)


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
