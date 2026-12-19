---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 70
---

# Voltage-Gated Channels

### Voltage-Gated Channels: Definition and Overview
Voltage-Gated Channels are specialized transmembrane proteins that form ion-selective pores in the [[cell membrane]]. They open or close (a process called gating) in response to changes in the transmembrane voltage. 
*   **Voltage-Gated Sodium Channels (NaV):** Crucial for the initiation and rapid depolarization phase of the [[action potential]]. They possess two gates: an activation gate (near the outside) and an inactivation gate (near the inside).
*   **Voltage-Gated Potassium Channels (KV):** Crucial for the repolarization phase. They typically possess a single gate that opens slowly in response to membrane depolarization.
*   **Voltage-Gated Calcium Channels (CaV):** Present in high concentrations in [[cardiac muscle]] and smooth muscle, contributing to prolonged action potentials (the plateau phase) and muscle contraction.

> [!warning] Diagram Alert
> Structure of a voltage-gated sodium channel showing the activation and inactivation gates, and a voltage-gated potassium channel with a single activation gate

### Generation of the Action Potential
An action potential is a rapid, all-or-none change in the [[membrane potential]], followed by a return to the [[resting membrane potential]]. It is driven by the sequential activation and inactivation of Voltage-Gated Channels.

#### 1. Resting State
*   The resting membrane potential is highly negative, approximately -70 to -90 mV.
*   The activation gate of the Voltage-Gated Sodium Channels is closed, preventing Na+ entry.
*   The inactivation gate of the Na+ channel is open.
*   Voltage-Gated Potassium Channels are closed.

#### 2. Depolarization Phase
*   An electrical or chemical stimulus brings the membrane potential to the threshold potential (around -55 mV).
*   This triggers a positive feedback loop (the Hodgkin cycle): reaching threshold causes simultaneous opening of a large number of Voltage-Gated Sodium Channels.
*   The activation gate snaps open, causing a massive sodium influx driven by steep electrochemical gradients.
*   The membrane potential rapidly rises, often overshooting 0 mV to become positive (e.g., +35 mV).

#### 3. Repolarization Phase
*   Within a fraction of a millisecond, the rising membrane voltage causes the inactivation gate of the Na+ channels to close, abruptly halting sodium influx.
*   Concurrently, the slower Voltage-Gated Potassium Channels fully open.
*   This results in a massive potassium efflux, rapidly returning the membrane potential to its negative resting state.

#### 4. Hyperpolarization (Undershoot)
*   Voltage-Gated Potassium Channels are slow to close.
*   Excess potassium efflux causes the membrane to temporarily become more negative than the normal resting membrane potential.
*   The Na+-K+ ATPase pump gradually restores the original ionic gradients.

| Feature | Voltage-Gated Sodium Channels | Voltage-Gated Potassium Channels |
| :--- | :--- | :--- |
| **Primary Role** | Rapid Depolarization | Rapid Repolarization |
| **Gating Kinetics** | Fast activation, fast inactivation | Slow activation, slow to close |
| **Gates Present** | Activation gate, Inactivation gate | Single activation gate |
| **Direction of Ion Flux** | Sodium influx (into cell) | Potassium efflux (out of cell) |

### Propagation of the Action Potential
Once generated, an action potential travels along the axon without decrement (loss of amplitude).

#### Mechanism of Propagation: Local Circuit Currents
*   The massive sodium influx during depolarization creates a region of positive charge inside the cell.
*   Positive charges spread longitudinally along the axoplasm (core of the axon) to adjacent resting membrane areas.
*   This local current flow depolarizes the adjacent membrane to threshold potential, opening its Voltage-Gated Sodium Channels and generating a "new" action potential.
*   Propagation is strictly unidirectional under normal conditions because the membrane immediately behind the advancing action potential is in the Refractory Period (due to Na+ channel inactivation).

#### Continuous vs. Saltatory Conduction
*   **Continuous Conduction:** Occurs in unmyelinated axons. Voltage-gated channels are distributed uniformly, and the action potential must be regenerated at every adjacent patch of membrane, making conduction relatively slow and energy-consuming.
*   **[[Saltatory Conduction]]:** Occurs in myelinated axons. The myelin sheath acts as an electrical insulator, preventing ion leakage.
    *   Voltage-Gated Sodium Channels are highly concentrated at the Nodes of Ranvier (the bare gaps in the myelin).
    *   The electrical current "jumps" through the extracellular fluid and axoplasm from one node to the next.
    *   **Benefits:** Dramatically increases conduction velocity and conserves metabolic energy because less total ion flux occurs, requiring less work by the Na+-K+ ATPase pump.

> [!warning] Diagram Alert
> Saltatory conduction in a myelinated axon showing local current flow jumping from one Node of Ranvier to the next

### Clinical Application: Channelopathies and [[Principal Cells#Pharmacology|Pharmacology]]
*   **Local Anesthetics (e.g., [[Lidocaine]], Bupivacaine):** Reversibly block Voltage-Gated Sodium Channels by binding to specific receptors within the channel pore. This prevents membrane depolarization, halting action potential generation and thereby blocking pain transmission.
*   **Channelopathies:** Genetic mutations affecting ion channel function. For example, mutations in muscle Na+ or Cl- channels cause myotonia (prolonged muscle contraction and delayed relaxation). Mutations in the cardiac Na+ channel (Nav1.5) can cause fatal [[cardiac arrhythmias]].
*   **Neurotoxins:** Toxins like Tetrodotoxin (TTX from pufferfish) and Saxitoxin bind to the extracellular side of Voltage-Gated Sodium Channels, blocking them and causing flaccid paralysis. 

*Mnemonic for Action Potential Phases:*
**D**on't **R**ush **H**ome **R**esting:
**D**epolarization (Na+ in)
**R**epolarization (K+ out)
**H**yperpolarization (K+ overshoot)
**R**esting State (Na+/K+ pump restores balance)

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
