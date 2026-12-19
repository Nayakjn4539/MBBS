---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 956
---

# Sulbactam

**Overview**
Sulbactam is a highly effective beta-lactamase inhibitor. It possesses weak inherent antibacterial activity on its own but is chemically combined with specific beta-lactam antibiotics to protect them from enzymatic destruction. By combining an antibiotic with sulbactam, the pharmacological lifespan of the antibiotic is extended and its [[Halogens as disinfectant#Antimicrobial Spectrum|antimicrobial spectrum]] is drastically broadened to combat resistant strains of bacteria.

> [!warning] Diagram Alert
> Mechanism of action illustrating sulbactam acting as a suicide inhibitor by irreversibly binding to the active site of a beta-lactamase enzyme, thereby protecting the beta-lactam ring of the co-administered antibiotic

**Mechanism of Action**
*   **Enzyme Inhibition:** Bacteria often develop [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]] by producing beta-lactamase enzymes (such as plasmid-mediated penicillinases), which cleave the beta-lactam ring of antibiotics.
*   **Suicide Inhibition:** Sulbactam structurally resembles beta-lactam antibiotics and binds irreversibly to the active site of the beta-lactamase enzymes. 
*   **Protection:** This irreversible binding neutralizes the enzyme, preventing it from hydrolyzing the companion beta-lactam antibiotic.
*   **Spectrum Expansion:** Without [[beta-lactamase inhibitors]], organisms like methicillin-sensitive Staphylococcus aureus (MSSA) are highly resistant to aminopenicillins. The addition of sulbactam successfully restores the clinical efficacy of the antibiotic against these beta-lactamase producing organisms.

**Common Fixed-Dose Combinations & Pharmacokinetics**
Because sulbactam must be present simultaneously with the antibiotic to protect it, it is provided in fixed-dose combinations. It is primarily administered via the intravenous route (IV) or intramuscular route (IM).

| Companion Drug | Route of Administration | Adult Dosage | Pediatric Dosage | Trade Names |
| :--- | :--- | :--- | :--- | :--- |
| **[[Ampicillin]]** | IV / IM | 1 g ampicillin + 0.5 g sulbactam *to* 2 g ampicillin + 1 g sulbactam every 6–8 hours | ≥ 1 year of age: 300 mg/kg every 6 hours (200 mg ampicillin + 100 mg sulbactam) | Not specified in sources |
| **[[Antibacterials that Inhibit Cell Wall Synthesis\|Ceftriaxone]]** | IV / IM | 1.0 g ceftriaxone + 0.5 g sulbactam vial | Adjusted based on weight | CEFTICHEK, SUPRAXONE |

*Note: Some formulations of ceftriaxone + sulbactam are also available in 250 mg + 125 mg vials for lower dosing requirements.*

**Therapeutic Uses**
*   **Empirical Therapy:** Used widely for the empirical treatment of severe infections where beta-lactamase producing organisms are suspected before culture results are available.
*   **Respiratory Infections:** Effective against resistant strains causing lower respiratory tract infections.
*   **Mixed Infections:** Useful in treating mixed aerobic and anaerobic infections (e.g., intra-abdominal and gynecological sepsis) due to the restored spectrum of the companion antibiotic.
*   **Combatting Resistance:** Co-formulation with ceftriaxone is specifically utilized to overcome emerging bacterial resistance patterns seen with third-generation cephalosporins.

**Adverse Effects**
The adverse effect profile of sulbactam combinations mirrors that of the parent beta-lactam antibiotics:
1.  **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** Can range from mild maculopapular rash and [[urticaria]] to life-threatening [[anaphylaxis]]. 
2.  **Gastrointestinal disturbances:** Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]]. Broad-spectrum use increases the risk of superinfections like Clostridium difficile infection (pseudomembranous colitis).
3.  **Local Reactions:** Pain at the IM injection site or phlebitis following IV infusion.

**Mnemonic**
> **SULBACTAM**
> **S**uicide inhibitor
> **U**sually combined with Ampicillin or Ceftriaxone
> **L**acks independent bactericidal action
> **B**locks beta-lactamase
> **A**llows parent drug to function
> **C**ombats resistant bacteria
> **T**argets penicillinases
> **A**dverse effects same as penicillins
> **M**akes MSSA susceptible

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
