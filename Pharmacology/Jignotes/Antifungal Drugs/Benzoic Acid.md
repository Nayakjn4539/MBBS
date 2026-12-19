---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1081
---

# Benzoic Acid

*Please note: Detailed pharmacological information regarding Benzoic acid is not from my sources (the provided excerpts only list it in the index), and you may want to independently verify that information.*

### **Overview of Benzoic Acid**
Benzoic acid is a traditional, topically applied antifungal agent utilized primarily for the management of superficial cutaneous mycotic infections. Because it lacks penetrative power on its own, it is almost never used as a monotherapy and is instead combined with a keratolytic agent to ensure adequate drug delivery into the [[epidermis]].

### **Formulation: Whitfield's Ointment**
The most clinically significant preparation of benzoic acid in dermatology and [[Principal Cells#Pharmacology|pharmacology]] is Whitfield's ointment. 

| Component | Concentration | Pharmacological Role |
| :--- | :--- | :--- |
| **Benzoic acid** | 6% | Acts as a fungistatic agent to halt the growth of the pathogenic fungi. |
| **Salicylic acid** | 3% | Acts as a keratolytic agent to shed the infected stratum corneum and promote penetration. |

### **Mechanism of Action**
*   **Fungistatic Action:** Benzoic acid does not directly kill fungi (fungicidal); rather, it exhibits fungistatic properties. It lowers the intracellular pH of the fungal cells, which subsequently inhibits vital enzymatic processes and severely impairs amino acid uptake and [[cellular metabolism]].
*   **Synergistic Penetration:** Because cutaneous mycoses (like dermatophytes) reside in the highly keratinized stratum corneum, benzoic acid struggles to reach the hyphae. The addition of salicylic acid breaks down [[Keratinocytes|keratin]] (via keratolysis), sloughing off the dead skin cells and allowing the benzoic acid to effectively reach the fungal elements.

> [!warning] Diagram Alert
> flowchart showing the synergistic action of salicylic acid breaking down keratin and enhancing the penetration of benzoic acid into the stratum corneum to inhibit fungal growth

### **Therapeutic Uses**
While largely superseded by modern azole antifungals (like [[clotrimazole]] or [[miconazole]]) and [[allylamines]] (like [[terbinafine]]), it is still used in resource-limited settings for:
1.  **[[Tinea pedis]]** (Athlete's foot): Applied topically to the web spaces of the toes.
2.  **[[Tinea corporis]]** (Ringworm of the body): Used for localized, non-severe patches.
3.  **[[Tinea capitis]]**: Occasionally used as an adjunct, though systemic therapy (like griseofulvin or terbinafine) is the definitive treatment.

### **Adverse Effects**
Due to its topical nature, systemic toxicity is extremely rare. Localized side effects include:
*   **Local irritation**: A mild burning or stinging sensation immediately after application.
*   **[[Acute Eczematous Dermatitis|Contact dermatitis]]**: Occasional localized erythema and pruritus.
*   **Excessive Peeling**: Due to the salicylic acid component, prolonged use can lead to overly thinned, sensitive skin.

### **Mnemonic**
To remember the components and function of Whitfield's Ointment, think of the **B.S.** needed to clear the skin:
*   **B** = **Benzoic acid** (Blocks growth/Fungistatic)
*   **S** = **Salicylic acid** (Sheds skin/Keratolytic)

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
