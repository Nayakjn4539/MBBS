---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1043
---

# Shorter oral Bedaquilline containing MDR regimen

### Shorter Oral Bedaquiline-Containing MDR/RR-TB Regimen

The **shorter oral Bedaquiline-containing regimen** is a standardized, all-oral treatment protocol designed to significantly reduce the duration of therapy for patients suffering from multidrug-resistant tuberculosis (MDR-TB) or rifampin-resistant tuberculosis (RR-TB) from the conventional 18-20 months down to 9-11 months. 

#### Patient Selection Criteria
The success of this shorter regimen strictly depends on appropriate patient selection. It is explicitly indicated for patients who meet the following criteria:
*   Confirmed [[National Tuberculosis Elimination Program\|MDR-TB]] or RR-TB diagnosis.
*   Confirmed susceptibility to [[Fluroquinolones|fluoroquinolones]] (resistance to this class must be thoroughly excluded).
*   No prior exposure to the second-line TB medicines utilized in this specific regimen for more than 1 month.
*   Lack of severe [[Tuberculosis#Extrapulmonary Tuberculosis|extrapulmonary tuberculosis]] complications (typically indicated for pulmonary TB).

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm and patient selection criteria for initiating the shorter oral bedaquiline mdr-tb regimen

#### Treatment Phases and Drug Composition
The regimen spans a total of 9 to 11 months and is divided into two distinct phases: the **Intensive Phase** and the **Continuation Phase**.

| Treatment Phase | Duration | Drugs Administered |
| :--- | :--- | :--- |
| **Intensive Phase** | 4 to 6 months | Bedaquiline (Bdq), [[Levofloxacin]] (Lfx), [[Clofazimine]] (Cfz), [[Pyrazinamide]] (Z), [[Ethambutol]] (E), High-dose Isoniazid (Hh), [[Ethionamide]] (Eto) |
| **Continuation Phase** | 5 months | Levofloxacin (Lfx), Clofazimine (Cfz), Pyrazinamide (Z), Ethambutol (E) |

*Note: Bedaquiline is specifically administered for a fixed duration of exactly 6 months (Bdq 6m), which may overlap slightly into the continuation phase if the intensive phase is completed in 4 or 5 months.*

#### Pharmacological Profile of Key Components
*   **Bedaquiline (Bdq):** A novel diarylquinoline that explicitly targets and inhibits mycobacterial ATP synthase, cutting off the energy supply of the bacilli. It has an exceptionally long terminal half-life (~160 days) and relies on CYP3A4 for hepatic metabolism. 
    *   *Major Toxicity:* Causes QTc prolongation; rigorous monitoring with a baseline and follow-up electrocardiogram (ECG) is mandatory.
*   **Levofloxacin (Lfx):** A highly bactericidal fluoroquinolone that works by inhibiting DNA gyrase. 
*   **Clofazimine (Cfz):** An agent originally used as an antileprotic drug that attacks the bacterial cell membrane. It accumulates in macrophages and adipose tissue. 
    *   *Major Toxicity:* Often causes reddish-black skin discoloration and [[ichthyosis]], which can be distressing to patients. 
*   **High-dose Isoniazid (Hh):** Utilizing a high dose (e.g., 900 mg/day instead of the standard 300 mg/day) can overcome low-level isoniazid resistance that frequently occurs due to the *inhA* mutation.
*   **Ethionamide (Eto):** An inhibitor of mycolic acid synthesis. It often causes severe gastrointestinal intolerance and requires co-administration with [[Vitamin B6|pyridoxine]] (Vitamin B6) to prevent neurotoxicity.

#### Important Clinical Considerations
1.  **ECG monitoring:** Since both Bedaquiline and Clofazimine independently prolong the [[QT interval]], their concurrent use requires vigilant cardiac monitoring to prevent [[cardiac arrhythmias]].
2.  **Hepatotoxicity:** The regimen features multiple potentially hepatotoxic drugs (Pyrazinamide, [[Isoniazid]], Ethionamide). Routine [[liver function tests]] (LFTs) are necessary.
3.  **Avoidance of CYP3A4 Inducers:** Drugs that strongly induce CYP3A4 (such as standard [[Rifampin]]) are generally omitted or strictly managed due to their ability to sub-therapeutically lower Bedaquiline concentrations.

#### Mnemonic for the Intensive Phase Drugs
To easily recall the 7 drugs given during the intensive phase (**B**dq, **L**fx, **C**fz, **Z**, **E**, **H**h, **E**to):
**"Brave Lions Can Zap Every Huge Elephant"**
*   **B**rave = **B**edaquiline
*   **L**ions = **L**evofloxacin
*   **C**an = **C**lofazimine
*   **Z**ap = **Z** (Pyrazinamide)
*   **E**very = **E**thambutol
*   **H**uge = **H**igh-dose Isoniazid
*   **E**lephant = **E**thionamide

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
