---
status: pending
tags: []
subject: Pharmacology
topic: Antileprotic Drugs
up: 1052
---

# Antitubercular drugs as antileprotics

### Antitubercular Drugs Used as Antileprotic Agents

Both [[tuberculosis]] and [[leprosy]] are chronic infections caused by organisms of the same genus, namely [[Mycobacterium tuberculosis]] and [[Mycobacterium leprae]]. Because of the shared structural and metabolic characteristics of these mycobacteria, several antitubercular drugs exhibit potent cross-activity and serve as vital antileprotic drugs. 

> [!warning] Diagram Alert
> Flowchart illustrating the shared cellular targets (RNA polymerase, DNA gyrase, ATP synthase) of antitubercular drugs on Mycobacterium leprae

#### 1. [[Rifampicin]] (Rifampin)
Rifampicin is a semisynthetic macrocyclic antibiotic that acts as the cornerstone for treating both tuberculosis and leprosy. 
*   **Mechanism of Action:** It binds strongly to the beta subunit of the DNA-dependent RNA polymerase (rpoB) within the bacilli, thereby forming a stable drug-enzyme complex that suppresses RNA synthesis and chain formation.
*   **Antileprotic Role:** It is the most rapidly acting and most cidal first-line antileprotic drug. *M. leprae* is highly sensitive to its action, and the drug efficiently eliminates both extracellular and intracellular bacilli. 
*   **Clinical Application:** It is an essential component of the standard [[multidrug therapy]] (MDT) for leprosy, universally combined with [[dapsone]] and [[clofazimine]] to achieve complete cure and prevent relapse. 
*   **Key Adverse Effects:** Hepatotoxicity, flu-like symptoms (with intermittent dosing), and harmless orange/red discoloration of body secretions (urine, sweat, tears). It is also a potent microsomal enzyme inducer (inducing CYP3A4 and others), which can lead to significant drug interactions.

#### 2. [[Fluroquinolones|Fluoroquinolones]] (Ofloxacin, Moxifloxacin, Pefloxacin)
Fluoroquinolones are broad-spectrum, synthetic antibacterial agents primarily targeting DNA replication, frequently utilized as second-line therapy for mycobacterial infections.
*   **Mechanism of Action:** They exert bactericidal activity by inhibiting DNA gyrase, an essential enzyme required for the supercoiling, transcription, and replication of bacterial DNA.
*   **Antileprotic Role:** Selected fluoroquinolones (specifically [[Ofloxacin]] and [[Moxifloxacin]]) are highly active and cidal against *M. leprae*. They are classified as second-line antileprotic agents and are utilized in alternative MDT regimens when first-line drugs cannot be used due to resistance or severe adverse effects.
*   **Key Adverse Effects:** Gastrointestinal upset, QT interval prolongation (particularly with Moxifloxacin), photosensitivity, and an increased risk of tendonitis or tendon rupture.

#### 3. Bedaquiline
Bedaquiline is a newer diarylquinoline antitubercular drug with a novel mechanism of action, primarily reserved for multidrug-resistant tuberculosis (MDR-TB), but with proven efficacy against the leprosy pathogen.
*   **Mechanism of Action:** It specifically targets and inhibits subunit c of the mycobacterial [[ATP synthase]] enzyme, thereby crippling the bacillary energy metabolism and ATP production. 
*   **Antileprotic Role:** While not currently a standard part of routine leprosy MDT, in vitro testing has demonstrated that Bedaquiline possesses potent activity against *M. leprae*. The human ATP synthase is 20,000 times less sensitive to this drug than the mycobacterial counterpart, providing excellent selective toxicity.
*   **Key Adverse Effects:** The most notable toxicity is prolongation of the QT interval on an electrocardiogram (ECG), requiring serial monitoring.

### Summary of Antitubercular Drugs with Antileprotic Activity

| Drug Class | Example Drugs | Mechanism of Action | Status in Leprosy Treatment |
| :--- | :--- | :--- | :--- |
| **Rifamycins** | Rifampicin | Inhibits DNA-dependent RNA polymerase | First-line; core component of multidrug therapy |
| **Fluoroquinolones** | Ofloxacin, Moxifloxacin | Inhibits DNA gyrase | Second-line; used in alternative regimens (cidal action) |
| **Diarylquinolines** | Bedaquiline | Inhibits mycobacterial ATP synthase | Demonstrated potent *in vitro* activity; potential future reserve drug |

**Mnemonic to remember Antituberculars used for Leprosy:**
Think of the phrase: **"R.A.F.T."** to cross the sea of Mycobacteria!
*   **R** = **Rifampicin** (The captain of the raft, 1st line)
*   **A** = **ATP synthase inhibitor** (**Bedaquiline**)
*   **F** = **Fluoroquinolones** (**Ofloxacin** / **Moxifloxacin**)
*   **T** = **Two diseases, One genus** (Tuberculosis & Leprosy both caused by *Mycobacterium*)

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
