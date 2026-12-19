---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 722
---
# Cistron

### Definition and Concept of Cistron

A cistron is fundamentally defined as the smallest unit of genetic expression. It represents a specific segment of a [[DNA Replication|DNA molecule]] that provides the genetic instructions to code for a single polypeptide chain or a specific subunit of a protein molecule. 

**Evolution of the Concept:**
Historically, geneticists followed the **"one gene-one enzyme"** hypothesis. However, because many complex [[Enzyme|enzymes]] and proteins are composed of multiple distinct polypeptide subunits (each coded by a different DNA segment), the modern and more accurate definition has evolved into the **"one cistron-one subunit"** concept.

---

### Classification Based on mRNA Transcript 

During [[transcription]], the information in the DNA cistrons is copied into messenger RNA (mRNA). Depending on the organism type, the resulting mRNA can carry the message of either one or multiple cistrons.

#### 1. Monocistronic mRNA
*   **Definition:** An mRNA transcript that contains the genetic information of only **one cistron**.
*   **Translation product:** Codes for exactly **one single polypeptide chain**.
*   **Occurrence:** This is the characteristic feature of virtually all eukaryotic mRNA. 

#### 2. Polycistronic mRNA
*   **Definition:** An mRNA transcript that contains the genetic information of **multiple cistrons** linked together.
*   **Translation product:** Codes for **more than one polypeptide chain** (multiple distinct proteins are translated from a single mRNA molecule).
*   **Occurrence:** This is a hallmark of prokaryotic mRNA. In bacteria, related genes are often clustered together into an [[operon]] (e.g., the [[Lac operon]]), which is transcribed into a single continuous polycistronic message.

> **Mnemonic:** 
> **P** for **P**! 
> **P**rokaryotic mRNA is **P**olycistronic.

---

### Comparison of Monocistronic and Polycistronic mRNA

| Feature | Monocistronic mRNA | Polycistronic mRNA |
| :--- | :--- | :--- |
| **Number of Cistrons** | One | More than one |
| **Number of Polypeptides Coded** | Single polypeptide | Multiple distinct polypeptides |
| **Primary Organism** | Eukaryotes | Prokaryotes (Bacteria) |
| **Associated Regulatory Unit** | Independent gene promoters | Grouped in an operon |

> [!warning] Diagram Alert
> comparison between monocistronic and polycistronic mRNA structure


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
