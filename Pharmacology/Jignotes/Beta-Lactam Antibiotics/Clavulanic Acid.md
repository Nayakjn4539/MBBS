---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 955
---

# Clavulanic Acid

**Overview & Classification**
*   Clavulanic acid is a potent β-lactamase inhibitor formulated in combination with various β-lactam antibiotics to overcome bacterial resistance.
*   While it has weak inherent antibacterial activity on its own, its primary function is to neutralize β-lactamase enzymes produced by resistant bacteria, thereby expanding the spectrum of activity of the companion antibiotic.

**Mechanism of Action**
*   Many bacteria develop [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]] by producing β-lactamase enzymes that hydrolyze and destroy the active structure of β-lactam antibiotics.
*   Clavulanic acid acts by binding to and neutralizing these β-lactamase enzymes.
*   This protective action prevents the degradation of the companion penicillin derivative, demonstrating profound pharmacological [[synergism]] (where the combination of two drugs is significantly more effective than either drug used separately).

> [!warning] Diagram Alert
> flowchart showing clavulanic acid binding to and neutralizing bacterial beta-lactamase enzymes, thereby protecting the beta-lactam antibiotic ring from enzymatic degradation

**Clinical Combinations and Therapeutic Uses**
Clavulanic acid is coformulated with specific [[aminopenicillins]] or [[Carboxy-Penicillin#Carboxypenicillins|carboxypenicillins]] to restore and expand their antimicrobial efficacy.

*   **[[Amoxicillin]] + Clavulanate**:
    *   This is a widely prescribed broad-spectrum antibiotic combination.
    *   It shows marked synergism against various bacterial pathogens that would otherwise be resistant to amoxicillin alone.
    *   *Special Note on [[Tuberculosis]]*: The combination of amoxicillin/clavulanate has doubtful or unproven efficacy in the treatment of tuberculosis and is not considered a reliable therapy for this disease.
*   **[[Ticarcillin]] + Clavulanate**:
    *   Ticarcillin is a semisynthetic penicillin that is highly active against *[[Pseudomonas aeruginosa]]*.
    *   The addition of clavulanic acid extends its spectrum to cover additional gram-negative aerobic organisms and anaerobic organisms, including *Stenotrophomonas maltophilia*.
    *   Historically, this combination has been utilized for the management of complex intra-abdominal infections and [[Treatment of Urinary Tract Infections|urinary tract infections]].
    *   *Note:* The manufacture of ticarcillin alone and in combination with clavulanate has been discontinued in the United States.

**Antibiotic Stewardship and Cautions**
*   **Avoid Overuse**: The routine use of broad-spectrum antibiotics like amoxicillin + clavulanate should be avoided when standard, less-expensive, narrow-spectrum antibiotics remain effective.
*   **Complications**: Widespread and indiscriminate use of these broad-spectrum combinations increases the risk of severe complications, including the development of *[[Clostridium difficile]]* infections, the emergence of methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]), and highly resistant urinary tract infections.

**Mnemonic**
*To remember the major companion drugs of Clavulanic Acid:*
**ACT** fast against Beta-Lactamases!
**A**moxicillin + **C**lavulanic Acid
**T**icarcillin + **C**lavulanic Acid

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
