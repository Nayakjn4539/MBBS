---
status: pending
tags: []
subject: Physiology
topic: Spinal Cord
up: 1158
---

# Wallerian Degeneration

### **Definition**
Wallerian degeneration (also referred to as orthograde degeneration) is the progressive structural breakdown and degenerative process that occurs in the segment of an axon lying distal to the site of a nerve injury, such as an axotomy (transection) or crushing injury.

### **Pathophysiology and Sequence of Events**
When a nerve fiber is severed, the subsequent degeneration involves highly coordinated changes occurring both distal to the injury site and proximally within the neuronal cell body (soma).

#### **Changes in the Distal Segment (Wallerian Degeneration)**
*   **Physical Separation:** The distal axon stump becomes physically and metabolically disconnected from the cell body, losing its supply of essential nutrients and structural proteins.
*   **Degeneration Timeline:** Degenerative changes typically commence rapidly, beginning within 24 hours of the inciting injury.
*   **Structural Breakdown:** Both the axon cylinder and its surrounding myelin sheath lose their structural integrity, undergoing rapid fragmentation and degeneration.
*   **Debris Clearance:** The resulting cellular debris must be cleared to make way for potential repair. This is actively phagocytosed by [[macrophages]].
*   **Role of Support Cells:** In the [[peripheral nervous system]], [[Leprosy|Schwann cells]] survive the degenerative phase, proliferate, and align to form guidance tracks (Büngner bands) while participating in debris clearance, paving the way for potential nerve regeneration.

#### **Changes in the Proximal Segment and Cell Body**
Simultaneous with distal degeneration, the proximal portion of the neuron undergoes a characteristic metabolic and morphologic response known as the **axonal reaction** or retrograde degeneration:
*   **Chromatolysis:** Within 36 hours of the injury, the rough endoplasmic reticulum (known as Nissl bodies) fragments and disappears. This causes the cytoplasm to lose its characteristic granular appearance.
*   **Cellular Swelling:** The cell body undergoes significant edematous swelling.
*   **Nuclear Displacement:** The [[nucleus]] is physically pushed to the periphery of the swollen cell.
*   **Axonal Retraction:** The proximal axon retracts slightly away from the immediate site of the mechanical injury.

> [!warning] Diagram Alert
> Flowchart illustrating the sequence of events in a neuron following axotomy, showing the distal Wallerian degeneration of the axon and myelin sheath alongside the proximal chromatolytic reaction in the swollen cell body

### **Comparison of Associated Neuronal Changes**

| Feature | Distal Segment (Wallerian degeneration) | Proximal Segment (Axonal reaction) |
| :--- | :--- | :--- |
| **Primary Target** | Axon and myelin sheath | Cell body (Soma) |
| **Timeline** | Begins within 24 hours | Noticeable within 36 hours |
| **Key Morphologic Change** | Fragmentation and debris formation | Cellular swelling and peripheral nucleus |
| **Organelle Alteration** | Loss of structural integrity | Destruction/fragmentation of Nissl bodies (chromatolysis) |
| **Cellular Response** | [[Phagocytosis]] by macrophages | Metabolic shift to support protein synthesis for axonal repair |

### **Regeneration Potential: CNS vs. PNS**
The location of the injured neuron heavily dictates its ability to successfully recover following Wallerian degeneration:
*   **Peripheral Nervous System (PNS):** Nerve regeneration is highly possible and heavily supported. The surviving Schwann cells form continuous guidance tubes for regenerating axonal sprouts, supported by locally secreted neurotrophins (like nerve growth factor) that facilitate orthograde growth.
*   **[[Central Nervous System]] (CNS) / Spinal Cord:** Regeneration is notoriously poor, abortive, or impossible. Unlike the PNS, the CNS environment is highly inhibitory to axonal sprouting. Following injury, excessive multiplication of glial cells forms a dense glial scar (primarily mediated by astrocytes), which physically and chemically blocks regenerating axons from reaching their targets.

*Mnemonic for Proximal Cell Body Changes in Nerve Injury:*
**S N A P**
*   **S**welling of the cell body
*   **N**issl bodies disappear (chromatolysis)
*   **A**xon retracts proximally
*   **P**eripheral displacement of the nucleus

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
