---
status: pending
tags: []
subject: Physiology
topic: Organization Of Nervous System
up: 1107
---

# Neuroglial Cells

## Definition and Overview
Neuroglial cells (or glia) are the non-neuronal supporting cells of the [[Examination of the Newborn#Nervous System|nervous system]]. While neurons are the functional units responsible for signal transmission, neuroglial cells provide the essential physical and metabolic support required for neurons to function optimally. 
*   They outnumber neurons by an order of magnitude (10 to 30 times more plentiful).
*   Unlike neurons, they **cannot conduct action potentials**, although they can be passively polarized by adjacent neural activity.
*   They retain the ability to divide and multiply throughout an individual's lifetime.

## General Functions of Neuroglia
*   Form the **mechanical matrix** in which neurons are embedded.
*   Provide **metabolic and nutritive support** for neurons.
*   Maintain the homeostasis of the [[Chemical acid-base buffer systems|interstitial fluid]] that bathes the neurons (acting as a sink or source for ions like K+).
*   Regulate blood flow through the brain.
*   **Insulate axons** (via the myelin sheath) and synapses, electrically isolating them from one another.
*   **Phagocytose neural debris** and foreign microbes.

> [!warning] Diagram Alert
> Flowchart classifying the different types of neuroglial cells in the central and peripheral nervous systems

## Classification of Neuroglial Cells

| Location | Types of Glial Cells | Primary Function |
| :--- | :--- | :--- |
| **[[Central Nervous System]] (CNS)** | Astrocytes | Blood-brain barrier, metabolic support, ion buffering |
| | Oligodendrocytes | Myelination of CNS axons |
| | Microglia | Phagocytosis (CNS [[macrophages]]) |
| | Ependymal cells | Line ventricles, related to [[cerebrospinal fluid]] |
| **[[Peripheral Nervous System]] (PNS)** | [[Leprosy\|Schwann cells]] | Myelination of PNS axons, nerve regeneration |
| | Satellite cells | Support neurons in peripheral ganglia |

*Mnemonic to remember CNS Glial Cells:* **A**stronauts **M**ake **O**utstanding **E**xplorers (**A**strocytes, **M**icroglia, **O**ligodendrocytes, **E**pendymal cells)

---

## Central Nervous System (CNS) Glia

### 1. Astrocytes (Astroglia)
Astrocytes are the largest, most abundant, and most structurally complex of the glial cells. They are characterized by their star-like shape with numerous radiating processes. 
*   **Types:**
    *   **Protoplasmic astrocytes:** Found primarily in the gray matter; they have a granular cytoplasm and thick, highly branched processes.
    *   **Fibrous astrocytes:** Found primarily in the white matter; they contain many [[intermediate filaments]] and have long, thin, less branched processes.
*   **Functions:**
    *   **Blood-Brain Barrier (BBB) Formation:** Their end-feet processes surround capillaries and induce the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] to form tight junctions, establishing the blood-brain barrier.
    *   **Nutritive Role:** Provide metabolic support to neurons.
    *   **Synaptic Clearing:** Isolate synapses and prevent neurotransmitter spillover. They take up excess potassium ions (K+) and neurotransmitters like glutamate and [[gamma-aminobutyric acid]] (GABA) from the [[synaptic cleft]].
    *   **Repair and Scarring:** Following CNS injury, they multiply and form a glial scar (gliosis) to segregate damaged tissue and restrict inflammation.

### 2. Oligodendrocytes (Oligodendroglia)
These are smaller cells with relatively few processes.
*   **Function:** They are responsible for forming and maintaining the myelin sheath around axons in the Central Nervous System.
*   **Mechanism:** A single oligodendrocyte extends multiple processes, each wrapping in a spiral fashion around several different axons to form internodal myelin segments.

### 3. Microglia
Microglia are the smallest glial cells in the CNS and are uniquely derived from macrophages outside the nervous system (mesodermal origin).
*   **Function:** Act as the resident **scavenger cells** and immune defense of the CNS.
*   **Mechanism:** When nervous tissue is damaged or infected, resting microglia activate, enlarge, and become mobile mononuclear phagocytes that eliminate cellular debris and microbes.

### 4. Ependymal Cells
These are ciliated [[Simple diffusion|epithelial cells]] that form a continuous lining.
*   **Location:** They line the surfaces of the brain ventricles and the central canal of the spinal cord.
*   **Function:** They are involved in the production, regulation, and movement of cerebrospinal fluid (CSF).

---

## Peripheral Nervous System (PNS) Glia

### 1. Schwann Cells
Schwann cells are the PNS equivalent of oligodendrocytes.
*   **Function:** Provide the myelin sheath for myelinated axons in the Peripheral Nervous System.
*   **Mechanism:** Unlike oligodendrocytes, a single Schwann cell wraps its entire cell body concentrically around a single internode of **one** axon. 
*   **Unmyelinated Fibers:** Schwann cells also engulf and support multiple unmyelinated axons without forming multiple myelin wrappings (they embed the fibers within their cytoplasm).
*   **Nerve Regeneration:** Following nerve injury (e.g., axotomy), Schwann cells phagocytose myelin debris and form a regeneration tube that guides the regenerating axon sprout back to its target (a key part of [[Wallerian degeneration]] and regeneration).

### 2. Satellite Cells
These cells surround the cell bodies of neurons within peripheral ganglia (e.g., dorsal root ganglia).
*   **Function:** Provide structural and metabolic support to peripheral neurons, maintaining the microenvironment in a manner similar to the role of astrocytes in the CNS.

---

## Applied Physiology & Clinical Significance

*   **Gliomas:** Because mature neurons generally cannot multiply, most intrinsic brain tumors in adults arise from dividing glial cells. Excessive multiplication can result in gliomas, which vary greatly in their level of malignancy.
    *   *[[Astrocytoma]] / Glioblastoma multiforme:* Derived from astrocytes.
    *   *[[Oligodendroglioma]]:* Derived from oligodendrocytes.
    *   *[[Ependymoma]]:* Derived from ependymal cells.
    *   *Schwannoma:* Derived from Schwann cells (e.g., an acoustic schwannoma on the eighth cranial nerve).
*   **Demyelinating Diseases:** Pathologies targeting myelin-producing glia lead to impaired [[action potential]] conduction.
    *   *[[Multiple Sclerosis]] (MS):* An autoimmune disease where antibodies and white blood cells attack the myelin sheath and oligodendrocytes in the CNS, leading to patchy demyelination, hyperpolarization (due to K+ leakage), and conduction failure.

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
