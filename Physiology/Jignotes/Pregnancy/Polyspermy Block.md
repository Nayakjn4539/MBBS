---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1062
---

# Polyspermy Block

**Definition**
Polyspermy is the abnormal fertilization of a single ovum by more than one spermatozoon. If this occurs, it results in a non-viable polyploid zygote. The polyspermy block is an essential sequence of physiological events during [[fertilization]] that ensures only the first successful sperm fully fuses with the oocyte, thereby preventing any additional sperm from entering.

---

### Preceding Events to the Polyspermy Block

Before the block can be initiated, the primary sperm must undergo maturation and penetrate the outer layers of the ovum:

1. **Capacitation**:
   * Occurs in the female genital tract. 
   * Uterine and fallopian tube fluids wash away inhibitory factors and [[cholesterol]] that cover the sperm's acrosome.
   * Results in a [[Adenylyl Cyclase-cAMP System|cAMP]]-mediated calcium influx that hyperactivates sperm motility and makes the acrosome structurally weaker and ready to release its enzymes.
2. **[[Acrosomal Reaction]]**:
   * The ovum is surrounded by multiple layers of [[granulosa cells]] and the zona pellucida.
   * The sperm's acrosome releases hyaluronidase to depolymerize the [[hyaluronic acid]] holding the granulosa cells together.
   * Release of proteolytic enzymes digests the tissue cells of the ovum, allowing the sperm head to bind with a receptor protein in the zona pellucida and penetrate it.
3. **Sperm-Oocyte Fusion**:
   * Within minutes of penetration, the sperm head and the oocyte fuse to form a single cell, triggering the mechanisms to block all other incoming sperm.

---

### Mechanism of the Polyspermy Block

The prevention of polyspermy is primarily achieved through a rapid structural and chemical transformation of the ovum's outer layers, divided into the **Cortical Reaction** and the **Zona Reaction**.

#### 1. The Cortical Reaction
* **Trigger**: Fusion of the first sperm head with the oocyte membrane.
* **Effector Structures**: Cortical granules, which are specialized, enzyme-filled vesicles located just beneath the oocyte's plasma membrane.
* **Action**: The fusion event triggers the rapid exocytosis of these cortical granules. 
* **Release**: The granules empty their contents, highly concentrated hydrolytic enzymes, into the perivitelline space (the gap between the oocyte and the zona pellucida).

#### 2. The Zona Reaction (Zona Hardening)
* **Target**: The zona pellucida (the thick glycoprotein layer surrounding the oocyte).
* **Structural Alteration**: The released hydrolytic enzymes from the cortical granules chemically modify the structural zona pellucida proteins, specifically altering ZP2 and ZP3 glycoproteins.
* **Hardening**: These biochemical changes cause the zona pellucida to rapidly thicken and harden.
* **Receptor Destruction**: The modification specifically destroys the sperm receptors on the zona pellucida. 
* **Result**: Without receptors to bind to, and facing an impenetrable hardened barrier, no other spermatozoa can dock or pass through to the ovum.

> [!warning] Diagram Alert
> flowchart showing the sequence from sperm-oocyte fusion triggering cortical granule exocytosis, leading to hydrolytic enzyme release and the subsequent hardening of the zona pellucida

---

### Summary of Fertilization and Polyspermy Prevention

| Phase | Key Structures / Molecules | Functional Consequence |
| :--- | :--- | :--- |
| **Capacitation** | Cholesterol removal, [[Ion channels and pores\|Calcium channels]] | Hyperactivation of sperm motility; prepares the acrosome |
| **Acrosomal Reaction** | Hyaluronidase, proteolytic enzymes | Digestion of granulosa cells and penetration of the zona pellucida |
| **Cortical Reaction** | Cortical granules, hydrolytic enzymes | Enzyme release triggered by sperm fusion into the perivitelline space |
| **Zona Reaction** | Zona pellucida, ZP2, ZP3 | Hardening of the barrier and loss of sperm receptors; blocks polyspermy |

---

**Mnemonic to Remember the Sequence of Fertilization Events:**
**C**lever **A**ssassins **S**trike **C**ortical **Z**ombies
* **C**apacitation
* **A**crosomal reaction
* **S**perm-oocyte fusion
* **C**ortical reaction
* **Z**ona hardening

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
