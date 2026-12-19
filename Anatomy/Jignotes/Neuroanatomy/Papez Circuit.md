---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1013
---
# Papez Circuit

The Papez circuit is a fundamental neuroanatomical pathway within the [[Limbic system]] that interconnects various deep brain structures. It was originally described by the American neurologist James Wenceslas Papez as a closed neural loop mediating emotion, and it is now widely recognized for its crucial role in memory consolidation.

#### Functional Significance
*   **Memory Consolidation:** The primary function of the circuit is the formation and processing of **long-term permanent memory**. 
*   **Emotional Regulation:** It serves as a major neuroanatomical circuit for *mediating emotion* and emotional behavior. 

#### Anatomical Components 
The circuit is a continuous, closed loop that sequentially interconnects the following structures:
1.  **[[Hippocampus]]** (Hippocampal formation)
2.  **[[Fornix]]**
3.  **Mammillary body** (part of the hypothalamus)
4.  Mammillothalamic tract
5.  Anterior nucleus of thalamus
6.  **Cingulate gyrus**
7.  Cingulum
8.  Parahippocampal gyrus

> [!warning] Diagram Alert
> Flowchart illustrating the sequential closed-loop connections of the Papez circuit from the hippocampus back to the hippocampus

#### The Pathway of the Circuit
The flow of neural impulses through the Papez circuit follows a specific, unidirectional sequence. 

| Origin Structure | Connecting Tract/Fasciculus | Target Destination |
| :--- | :--- | :--- |
| **Hippocampus** | Fornix | **Mammillary body** |
| **Mammillary body** | Mammillothalamic tract | Anterior nucleus of thalamus |
| Anterior nucleus of thalamus | Thalamocortical projections | **Cingulate gyrus** |
| **Cingulate gyrus** | Cingulum | Parahippocampal gyrus |
| Parahippocampal gyrus | Direct cortical connections | **Hippocampus** |

*Note: The loop is completed when the parahippocampal gyrus projects back into the hippocampal formation.*

#### Mnemonic to Remember the Pathway
To remember the sequence of the Papez Circuit, use the following mnemonic:

***H*ungry *F*armers *M*ake *M*any *A*pples *C*runch *C*onstantly *P*ast *H*arvest**

*   ***H*ungry:** Hippocampus
*   ***F*armers:** Fornix
*   ***M*ake:** Mammillary body
*   ***M*any:** Mammillothalamic tract
*   ***A*pples:** Anterior nucleus of thalamus
*   ***C*runch:** Cingulate gyrus
*   ***C*onstantly:** Cingulum
*   ***P*ast:** Parahippocampal gyrus
*   ***H*arvest:** Hippocampus (Loop returns)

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
