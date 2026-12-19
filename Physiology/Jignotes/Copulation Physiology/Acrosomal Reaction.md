---
status: pending
tags: []
subject: Physiology
topic: Copulation Physiology
up: 1059
---

# Acrosomal Reaction

### Definition and Context
The acrosomal reaction is a critical, irreversible exocytotic event during the process of [[fertilization]]. It occurs after a spermatozoon has successfully navigated the female genital tract and adhered to the ovum. During this reaction, the acrosome (a specialized, cap-like vesicle at the anterior head of the sperm) releases highly potent lytic enzymes to degrade the protective barriers surrounding the oocyte, allowing for successful sperm-egg fusion. 

> [!warning] Diagram Alert
> Flowchart illustrating the sequence of events from sperm capacitation to the acrosomal reaction, enzymatic release, and penetration of the zona pellucida

### Prerequisite: Capacitation
Before the acrosomal reaction can occur, the sperm must undergo a preparatory phase known as capacitation.
*   **Location:** Occurs within the female genital tract following [[ejaculation]].
*   **Mechanism:** Inhibitory factors from seminal fluid are washed away, and cholesterol is depleted from the sperm membrane, increasing its fluidity and permeability to calcium.
*   **Outcome:** Capacitation makes the spermatozoon hypermobile and structurally capable of adhering to the ovum. 

### Steps of the Acrosomal Reaction
The process involves a highly coordinated sequence of biochemical and structural changes:

1. **Sperm Binding:** 
   The capacitated sperm reaches the ovum and adheres to species-specific receptors on the zona pellucida (a thick glycoprotein layer surrounding the egg).
   
2. **Membrane Fusion and Exocytosis:** 
   The binding triggers massive calcium influx into the sperm head. This causes the outer acrosomal membrane to fuse with the overlying sperm plasma membrane at multiple sites, creating pores.

3. **Release of Lytic Enzymes:**
   The acrosome acts essentially as a modified lysosome, releasing its enzymatic contents locally. Key enzymes include:
   *   **Hyaluronidase:** Breaks down the hyaluronic acid polymer cementing the cumulus cells (corona radiata) together, allowing the sperm to pass through this outer cellular layer.
   *   **Acrosin:** A trypsin-like protease that specifically digests a pathway through the zona pellucida.

4. **Penetration:** 
   Aided by the localized enzymatic digestion and the intense mechanical whipping of the hyperactivated sperm tail, the spermatozoon penetrates the zona pellucida and reaches the perivitelline space.

### Post-Acrosomal Events 
Once the acrosomal reaction successfully allows a single sperm to traverse the barriers:
*   **Sperm-Oocyte Fusion:** The sperm head membrane fuses with the oocyte membrane (oolemma), and the sperm nucleus enters the egg cytoplasm.
*   **[[Polyspermy block]]:** To prevent multiple sperms from entering (which would cause lethal polyploidy), the fertilized ovum instantly triggers the cortical reaction. Cortical granules inside the egg release enzymes that harden the zona pellucida and destroy its sperm receptors, effectively locking out the remaining sperms.
*   **Sperm Disintegration:** The millions of remaining sperms that failed to penetrate disintegrate and liquefy in the female genital tract.

### Memory Aid / Mnemonic
To remember the sequence of sperm penetration steps, use the mnemonic **CAPZ**:
*   **C** - **Capacitation** (sperm prep)
*   **A** - **Acrosomal reaction** (enzyme release)
*   **P** - **Penetration** of the cumulus cells
*   **Z** - **Zona pellucida** digestion and fusion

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
