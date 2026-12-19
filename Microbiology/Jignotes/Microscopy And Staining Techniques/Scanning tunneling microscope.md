---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 13
---

# Scanning tunneling microscope

### Scanning Tunneling Microscope and Scanning Probe Microscopes

The scanning tunneling microscope belongs to a specialized class of devices known as scanning probe microscopes. 

#### Mechanism of Action
*   The microscope operates by moving a sharp probe directly over the surface of the object being examined.
*   As it scans, it measures the microscopic surface features of the specimen, generating a highly detailed map of the surface.

> [!warning] Diagram Alert
> schematic diagram showing the sharp probe of a scanning probe microscope moving over a specimen surface to map individual atoms and molecules

#### Types of Scanning Probe Microscopes
The provided sources categorize this class of microscopes into two primary examples:
1.  **Scanning tunneling microscope**
2.  **[[Atomic force microscope]]**

#### Scientific and Clinical Uses
*   **Surface visualization:** Enables scientists to directly view individual atoms or molecules on the surface of a specimen.
*   **Molecular interactions:** Used to study interactions between [[Protein|proteins]], such as those found in the bacterium *[[Escherichia coli]]*.
*   **Nucleic acid studies:** Can be used to view fragments of [[DNA]] and highlight [[Enzyme|enzymes]] attached to the [[DNA Replication|DNA molecule]] (as demonstrated specifically by atomic force microscopy).

#### Parts, Advantages, and Disadvantages
*(Note: Detailed information regarding specific mechanical parts, explicit advantages, and disadvantages is not present in the provided sources. The points below represent what can be derived from the available text).*

*   **Parts:** The only structural component explicitly detailed in the text is the sharp probe used to scan the object's surface. 
*   **Advantages:** Its primary advantage is its immense resolving power, granting the ability to visualize structures as small as single atoms, molecules, and enzymes on a surface.
*   **Disadvantages:** Specific disadvantages are not mentioned in the provided sources.

#### Summary Table: Scanning Probe Microscopy Features

| Feature | Description |
| :--- | :--- |
| **Microscope Class** | Scanning probe microscopes |
| **Key Component** | Sharp probe |
| **Core Mechanism** | Measures surface features by moving the probe over the object |
| **Target Structures** | Atoms, molecules, proteins, DNA, enzymes |
| **Examples** | Scanning tunneling microscope, atomic force microscope |

*Mnemonic to remember STM/AFM Capabilities:*
**"S.A.M.P.L.E."**
*   **S**harp probe
*   **A**toms visualized
*   **M**olecules visualized
*   **P**rotein interactions (*Escherichia coli*)
*   **L**acks detailed disadvantages in text
*   **E**nzymes attached to DNA

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
