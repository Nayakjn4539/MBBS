---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1036
---
# Clofazimine

Clofazimine is a highly lipophilic phenazine dye and fat-soluble riminophenazine dye that serves as a pivotal agent in the management of mycobacterial infections. Initially developed for [[leprosy]] in 1969, it is now recommended by the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) as a core "Group A" second-line therapy for multidrug-resistant tuberculosis (MDR-TB) and rifampin-resistant tuberculosis (RR-TB). 

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of action, tissue accumulation, and resistance pathways of Clofazimine in Mycobacteria

#### Mechanism of Action
The exact bactericidal mechanisms are multifactorial:
* **DNA Binding:** It binds to mycobacterial [[DNA]], disrupting normal replication and cellular function.
* **[[Oxidative Stress]]:** Due to its unique redox properties, it undergoes intracellular cycling that leads to the generation of highly cytotoxic oxygen radicals (reactive oxygen species) which are lethal to the bacteria.
* **Anti-inflammatory Effects:** Possesses intrinsic anti-inflammatory and anti-immune activities, which specifically helps prevent or suppress erythema nodosum leprosum (ENL) in leprosy patients.

#### Antimicrobial Spectrum
Clofazimine exhibits a broad mycobacterial spectrum:
* **Highly Bactericidal:** *[[Mycobacterium leprae]]*.
* **Active Against:** *[[Mycobacterium tuberculosis]]* (including [[National Tuberculosis Elimination Program\|MDR-TB]] and RR-TB strains). 
* **Nontuberculous Mycobacteria (NTM):** Shows potent activity against the *Mycobacterium avium complex* (MAC), *Mycobacterium abscessus*, and *Mycobacterium ulcerans* (the causative agent of Buruli ulcer).

#### Mechanisms of Resistance
Resistance is relatively rare but can occur via specific genetic mutations affecting efflux pumps or drug activation:
1. **`Rv0678` Mutation:** This is a repressor gene mutation that upregulates the `mmpS5-mmpL5` efflux pump. It confers cross-resistance between clofazimine and bedaquiline.
2. **`pepQ` Mutation:** Also leads to increased drug efflux and cross-resistance with bedaquiline.
3. **`Rv1979c` Mutation:** Confers specific resistance to clofazimine without affecting bedaquiline susceptibility.

#### Pharmacokinetics (ADME)

| Parameter | Characteristic Details |
| :--- | :--- |
| **Absorption** | Oral bioavailability is 45% to 60%. Absorption is increased 2-fold by high-fat meals and decreased by 30% with concurrent antacids. |
| **Distribution** | Highly lipophilic with a massive [[volume of distribution]] (~10,000 L). Accumulates intensely in tissues, especially within [[macrophages]] and the reticuloendothelial system, forming crystalline deposits. Notably, it **does not penetrate the [[central nervous system]] (CNS)**. |
| **Metabolism** | Metabolized in the liver via four main steps: hydrolytic dehalogenation, hydrolytic deamination, glucuronidation, and hydroxylation. |
| **Elimination** | Highly prolonged elimination with a terminal half-life ($t_{1/2}$) of approximately 35 days, which allows for intermittent dosing regimens. |

#### Therapeutic Uses
* **Drug-Resistant Tuberculosis:** Integral part of the WHO shorter regimen (9 to 12 months) for MDR-TB and RR-TB.
* **Leprosy:** Used as a standard component of [[multidrug therapy]] (MDT) along with [[rifampin]] and [[dapsone]]. It prevents erythema nodosum leprosum reactions.
* **Other Mycobacterial Infections:** Useful for NTM infections and chronic skin ulcers caused by *Mycobacterium ulcerans*.

#### Adverse Effects
Because of its high tissue penetration, its toxicities are heavily localized to the skin and [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]:
* **Dermatological:** Causes a characteristic pink to reddish-black discoloration of skin, eyes, and body secretions, which can be stigmatizing and takes months to years to fully resolve. It can also cause severe [[ichthyosis]] (dry, scaly skin).
* **Gastrointestinal:** GI intolerance is common (40-50%). Accumulation of the drug leads to crystal deposition in the [[intestinal mucosa]], liver, [[spleen]], and abdominal lymph nodes. This manifests as [[Chronic abdominal pain|abdominal pain]], eosinophilic enteritis, and other severe enteropathies that may occasionally require surgical intervention.
* **Cardiac:** Associated with the prolongation of the [[QT interval]] on an electrocardiogram (ECG).

#### Drug Interactions
* **Dapsone:** Co-administration may inhibit the beneficial anti-inflammatory properties of clofazimine.
* **Antacids:** Decreases the oral absorption of clofazimine.

---
**Mnemonic for Clofazimine:**
**C.L.O.F.A.Z.**
* **C**olors the skin (pink to reddish-black discoloration)
* **L**eprosy & Long half-life (~35 days)
* **O**xygen radicals generated (mechanism of action)
* **F**at-soluble (forms crystals in tissues)
* **A**bdominal pain (enteritis/mucosal crystal deposition)
* **Z**ero CNS penetration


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
