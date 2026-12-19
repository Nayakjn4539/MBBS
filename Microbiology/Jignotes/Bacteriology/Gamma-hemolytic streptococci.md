---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 122
---
# Gamma-hemolytic streptococci

### Overview of Gamma-Hemolytic Streptococci
**Gamma-hemolytic streptococci** (also known as non-hemolytic streptococci) are a class of **Streptococcus species** that cause no color change or lysis of **[[Red Cells|erythrocytes]]** when cultured on **blood agar**. Unlike beta-hemolytic strains that completely lyse red blood cells (creating a clear zone) and alpha-hemolytic strains that partially lyse them (creating a green zone), gamma-hemolytic strains leave the surrounding medium completely unchanged.

The most medically significant organisms in this category belong to **Lancefield Group D**, which is further subdivided into two major categories:
1.  **Enterococcus species** (formerly Group D Enterococci)
2.  **Non-enterococcal Group D streptococci**

---

### 1. Enterococcus Species
**Enterococci** are normal commensal flora of the human **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]** and **genitourinary tract**. They are opportunistic pathogens that frequently cause **[[nosocomial infections]]**. The most common clinical isolates are **Enterococcus faecalis** and **Enterococcus faecium**.

#### Clinical Manifestations
*   **Urinary tract infections** (UTIs), particularly in hospitalized patients or those with urinary catheters.
*   **Intra-abdominal abscesses** and **[[peritonitis]]** (often polymicrobial).
*   **[[Infective endocarditis]]**, particularly associated with intravenous drug users.
*   **Wound infections**.

#### Treatment & Drug Resistance
Enterococci are notorious for their intrinsic and acquired antibiotic resistance.
*   **Intrinsic Resistance:** They are naturally resistant to **cephalosporins** and exhibit low-level resistance to **[[aminoglycosides]]** and **penicillin**.
*   **First-line Treatment:** Typically requires a synergistic combination of **[[Ampicillin]]** and **[[Gentamicin]]**.
*   **Vancomycin-resistant enterococci (VRE):** *E. faecium* is more likely to be VRE than *E. faecalis*. This resistance is mediated by the *vanA*, *vanB*, or *vanC* genes, which alter the cell wall precursors from D-ala-D-ala to D-ala-D-lactate or D-ala-D-serine, preventing vancomycin from binding.
*   **Drugs for VRE:** **[[Linezolid]]** or **[[Daptomycin]]**.

---

### 2. Non-Enterococcal Group D Streptococci
This group primarily consists of **Streptococcus gallolyticus** (formerly known as **Streptococcus bovis**) and **Streptococcus equinus**. They are also normal inhabitants of the bowel but differ clinically and biochemically from enterococci.

#### Clinical Manifestations
*   **Bacteremia** and **[[Sepsis|Septicemia]]**.
*   **Subacute bacterial endocarditis**.
*   **Crucial Clinical Link:** Infection with *S. gallolyticus* (*S. bovis*) is uniquely and strongly associated with **[[colorectal carcinoma]]** and **[[rectal polyps]]**. Any patient presenting with *S. gallolyticus* bacteremia or endocarditis must immediately undergo a colonoscopy to rule out gastrointestinal malignancies.

#### Treatment
*   Unlike enterococci, non-enterococcal Group D streptococci are highly susceptible to **penicillin**.

---

### Laboratory Diagnosis & Identification

> [!warning] Diagram Alert
> Flowchart demonstrating the stepwise biochemical differentiation of Gram-positive cocci in chains, branching into catalase-negative results, then bile esculin testing, and finally 6.5% NaCl / PYR testing to separate Enterococcus from Streptococcus gallolyticus.

#### General Microscopic & Cultural Features
*   **Gram Stain:** **Gram-positive cocci** arranged in pairs or short chains.
*   **[[Biochemical Tests for bacterial Identification#Catalase Test|Catalase test]]:** Negative (differentiates from staphylococci).
*   **MacConkey agar:** Enterococci grow as tiny, deep pink colonies (lactose fermenters).

#### Biochemical Differentiation
To differentiate between **Enterococcus** and **Non-enterococcal Group D streptococci**, specific biochemical markers are utilized:

| Biochemical Test | Enterococcus (*E. faecalis*, *E. faecium*) | Non-Enterococcus Group D (*S. gallolyticus*) |
| :--- | :--- | :--- |
| **Bile esculin test** | Positive (Hydrolyzes esculin to form black color) | Positive (Hydrolyzes esculin to form black color) |
| **6.5% NaCl tolerance** | **Positive** (Grows in high salt) | **Negative** (Cannot tolerate high salt) |
| **PYR test** | **Positive** | **Negative** |
| **Heat tolerance (60°C for 30 min)** | Positive | Negative |
| **Antibiotic susceptibility** | Resistant to Penicillin | Sensitive to Penicillin |

---

### Memory Aids & Mnemonics

**Mnemonic for *Streptococcus bovis* (*S. gallolyticus*) Clinical Pearls:**
**BOVIS**
*   **B**lood infections (**Septicemia** / **Endocarditis**)
*   **O**ncology connection (**Colorectal carcinoma**)
*   **V**ery **I**ntolerant to **S**alt (Negative for **6.5% NaCl tolerance**)

**Mnemonic for Enterococcus Infections:**
**CUE**
*   **C**atheters / **Colitis** (intra-abdominal infections)
*   **U**rinary tract infections
*   **E**ndocarditis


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
