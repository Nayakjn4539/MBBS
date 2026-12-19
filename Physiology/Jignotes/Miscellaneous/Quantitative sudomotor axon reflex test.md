---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1547
---

# Quantitative sudomotor axon reflex test

*Please note: The comprehensive details regarding the procedure, mechanism, and clinical application of this test incorporate external medical knowledge beyond the provided texts and should be independently verified. The provided materials identify QSART primarily as an advanced sympathetic autonomic function test.*

### **Overview of Quantitative Sudomotor Axon Reflex Test (QSART)**
The **Quantitative Sudomotor Axon Reflex Test** (QSART) is a specialized, non-invasive **Autonomic function test** designed to evaluate the integrity and function of the postganglionic **[[Autonomic Nervous System|sympathetic nervous system]]**. Specifically, it assesses the **sudomotor fibers** that innervate the **sweat glands** to help diagnose **sudomotor failure** and small fiber neuropathies. 

Because autonomic dysfunctions are frequently seen in metabolic diseases, QSART is routinely integrated into clinical management for early detection of neuropathies.

### **Clinical Indications**
QSART is primarily indicated to diagnose and evaluate conditions affecting the **small unmyelinated C-fibers** of the **autonomic nervous system**.
*   **Small fiber neuropathy**: Often presents with burning pain, numbness, and tingling.
*   **Autonomic neuropathy**: Commonly secondary to metabolic diseases like **[[diabetes mellitus]]**.
*   **Complex regional pain syndrome** (CRPS).
*   **Sudomotor failure**: To differentiate between preganglionic and postganglionic autonomic lesions.
*   **Sjögren's syndrome** and other autoimmune or amyloidosis-related neuropathies.

### **Mechanism: The Axon Reflex**
The test relies on a principle called the **[[axon reflex]]**. 
1.  **Stimulation:** A chemical stimulant, typically **[[acetylcholine]]**, is driven into the skin using a mild electrical current (iontophoresis).
2.  **Afferent Pathway:** The acetylcholine binds to local bare nerve endings, initiating an action potential that travels *antidromically* (backward) up the sensory nerve branch.
3.  **Branch Point & Efferent Pathway:** The impulse reaches a branch point in the nerve and travels *orthodromically* (forward) down an adjacent branch of the same nerve fiber.
4.  **Effector Response:** The impulse reaches a neighboring **eccrine sweat gland**, stimulating it to produce sweat. The sympathetic postganglionic fibers release acetylcholine to activate **[[muscarinic receptors]]** on the sweat glands.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of the sudomotor axon reflex: Application of acetylcholine -> Antidromic impulse up sensory nerve -> Branch point -> Orthodromic impulse down sympathetic fiber -> Sweat gland stimulation and sweat production

### **Procedure**
*   **Patient Preparation:** Discontinue medications that affect sweating (e.g., anticholinergics, antihistamines, and certain antidepressants) 48 hours prior to the test.
*   **Electrode Placement:** Specialized capsule electrodes are placed on standard anatomical sites, typically:
    *   *Forearm* (volar aspect)
    *   *Proximal leg* (lateral aspect)
    *   *Distal leg* (medial aspect)
    *   *Foot* (dorsum)
*   **Iontophoresis:** A mild electrical current (e.g., 2 mA for 5 minutes) drives **acetylcholine** into the skin.
*   **Measurement:** A **sudorometer** attached to the capsules continuously measures the humidity (sweat volume) produced over time (usually 5–10 minutes post-stimulation).

### **Interpretation of Results**
The output is mapped on a graph showing sweat volume over time, which is then compared to age- and gender-matched normative data.

| **Result Pattern** | **Clinical Interpretation** | **Potential Underlying Pathology** |
| :--- | :--- | :--- |
| **Normal Response** | Brisk and adequate sweat production matching normative data. | Intact postganglionic sympathetic sudomotor fibers. |
| **Reduced/Absent Sweating** | Lower than normal sweat output or complete lack of sweat. | **Postganglionic sympathetic lesion**, advanced **small fiber neuropathy**, or **sudomotor failure**. |
| **Persistent/Excessive Sweating** | Sweat production continues well beyond the stimulus or is abnormally high. | Early, hyperactive stages of neuropathy or **Complex regional pain syndrome**. |
| **Length-Dependent Loss** | Absent sweating at the foot/distal leg but normal at the forearm. | Distal symmetric polyneuropathy (classic in **diabetes mellitus**). |

### **Advantages and Limitations**
*   **Advantages:** It provides an objective, quantitative measure of postganglionic sympathetic function. It is highly sensitive for detecting **distal small fiber neuropathy**.
*   **Limitations:** It cannot assess the preganglionic pathways. Variations in skin temperature, hydration, and certain medications can confound the results.

> **Mnemonic for QSART Sites:**
> **F**our **P**oints **D**etect **F**ailure
> **F**orearm, **P**roximal leg, **D**istal leg, **F**oot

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
