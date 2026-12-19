---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 71
---

# Conjugation

**Conjugation** is a primary mechanism of **horizontal gene transfer** wherein genetic material is directly transferred from one **bacterial cell** to another. 

*   **Mechanism of Action**: It is mediated by an **F plasmid** (also known as a **sex plasmid**, **fertility factor**, or **transfer factor**). 
*   **Physical Connection**: The process strictly requires the formation of a **sex pilus** (or **conjugation tube**), which acts as a physical bridge connecting the donor bacterium to the recipient bacterium.

> [!warning] Diagram Alert
> Two bacterial cells connected by a sex pilus, showing the transfer of a circular F plasmid from the F+ donor to the F- recipient

### **Cellular Roles in Conjugation**
*   **Donor Cell**: The bacterium that contains the **F plasmid** and initiates the transfer. It is designated as **F+**.
*   **Recipient Cell**: The bacterium that lacks the **F plasmid** and receives the genetic material. It is designated as **F-**.
*   **Sex Pilus**: A hollow protein appendage produced by the donor cell that binds to the recipient, retracting to bring the cells into direct contact.

### **Types of Conjugation**
Conjugation is classified based on the state of the plasmid and its integration with the host's DNA:

#### 1. Simple Conjugation (F+ × F- Mating)
*   The **donor bacterium** contains a free-floating **F plasmid**.
*   A single strand of the plasmid DNA is transferred across the pilus to the recipient.
*   Both the donor and recipient synthesize the complementary DNA strand.
*   **Result**: The recipient cell becomes **F+** (it can now act as a donor in future encounters).

#### 2. High Frequency Recombination (Hfr) Conjugation
*   Occurs when the **F plasmid** integrates directly into the **bacterial chromosome**.
*   During conjugation, the plasmid attempts to transfer itself but drags a portion of the host's **chromosomal DNA** along with it.
*   The fragile connection usually breaks before the entire chromosome can be transferred.
*   **Result**: The recipient incorporates new chromosomal genes (stable gene transfer) but typically remains **F-** because it rarely receives the complete **F factor**.

#### 3. F' (F prime) Conjugation
*   An integrated **F plasmid** in an Hfr cell excises imprecisely from the chromosome.
*   The excised plasmid accidentally carries a small fragment of **chromosomal DNA** with it.
*   **Result**: The resulting **F' plasmid** is transferred to an F- cell, bringing specific host genes into the recipient alongside the plasmid.

#### 4. R Plasmid Conjugation (Resistance Transfer)
*   Involves the transfer of an **R plasmid** (Resistance plasmid).
*   **Clinical Significance**: This is the most common mode of spread for **antibiotic resistance** among bacteria. 
*   It easily transfers multiple drug-resistance genes between commensal and pathogenic bacteria (e.g., *Staphylococcus aureus*, *Escherichia coli*, *Klebsiella*, *Pseudomonas*).
*   This transfer occurs readily in the human intestine, heavily driven by the selection pressure created by oral **antibiotic therapy**.

#### 5. Col Plasmid Conjugation
*   Involves the transfer of an **F plasmid** that carries **bacteriocin genes**.
*   These genes produce proteins (bacteriocins) that are toxic to other competing bacterial strains, giving the recipient a survival advantage.

### **Summary Table: Plasmids in Conjugation**

| Type of Plasmid | Primary Trait Transferred | Clinical/Biological Significance |
| :--- | :--- | :--- |
| **F Plasmid** | **Fertility factor** / **Sex pilus** | Enables basic bacterial conjugation and continuous gene propagation. |
| **R Plasmid** | Drug resistance genes | Responsible for the rapid spread of **multidrug resistance** in healthcare settings. |
| **Col Plasmid** | **Bacteriocin** | Produces competitive toxins to inhibit other bacterial strains. |

### **Mnemonic**
To remember the key mandatory requirements and clinical relevance of Conjugation, remember **P-C-R**:
*   **P** - **Pilus** (Required to establish the initial connection).
*   **C** - **Cell-to-cell contact** (Direct physical contact is mandatory).
*   **R** - **Resistance plasmids** (The most clinically significant element transferred, leading to drug resistance).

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
