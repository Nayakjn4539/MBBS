---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 993
---

# Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy

[[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]] is the classical example of an acute demyelinating polyneuropathy affecting the [[peripheral nervous system]]. It is a rapid-onset, potentially life-threatening disorder characterized by immune-mediated damage to the myelin sheath of peripheral nerves.

### Etiology and Pathogenesis
*   **Immune-Mediated Damage:** The condition has a strong autoimmune etiology, leading to targeted destruction of peripheral nerves.
*   **Infectious Triggers:** The aberrant immune response is frequently triggered by a preceding viral or bacterial infection. A notable classic viral trigger is the [[Epstein-Barr virus]] (EBV), with Guillain-Barré syndrome occurring as a severe complication of [[infectious mononucleosis]]. 
*   **Mechanism of Injury:** The primary pathologic reaction to injury in this syndrome is segmental demyelination. The autoantibodies attack the myelin sheath (and sometimes the underlying axon), resulting in an axonopathy or blocked saltatory conduction.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of Guillain-Barré syndrome from preceding Epstein-Barr virus infection to autoimmune segmental demyelination and altered CSF profile

### Laboratory Diagnosis and CSF Findings
The most critical and high-yield diagnostic feature of Guillain-Barré syndrome is found during [[cerebrospinal fluid]] analysis following a [[lumbar puncture]]. 

*   **Albuminocytologic dissociation:** This is the hallmark laboratory finding in the cerebrospinal fluid. 
*   **Definition of the Phenomenon:** It is characterized by markedly increased CSF proteins (albumin) *without* any significant increase in the cell count (cytologic components/leukocytes).

### Clinicopathological Summary

| Feature | Description |
| :--- | :--- |
| **Disease Category** | Acute inflammatory demyelinating polyneuropathy |
| **Pathological Process** | Segmental demyelination of peripheral nerves |
| **Underlying Etiology** | Autoimmune etiology, often post-infectious |
| **Classic Infectious Trigger** | Epstein-Barr virus (infectious mononucleosis) |
| **Diagnostic CSF Finding** | Albuminocytologic dissociation |

> **Mnemonic for GBS / AIDP:**
> Remember the acronym **AIDP** to recall the core exam-tested concepts:
> **A**utoimmune etiology targeting peripheral nerves
> **I**nfectious trigger (like Epstein-Barr virus)
> **D**emyelination (specifically segmental demyelination)
> **P**rotein elevation in CSF without cell elevation (albuminocytologic dissociation)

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
