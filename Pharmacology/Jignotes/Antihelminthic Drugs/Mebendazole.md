---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1216
---

# Mebendazole

### Overview
Mebendazole is a synthetic benzimidazole derivative and a highly effective, broad-spectrum anthelmintic agent used primarily for the treatment of intestinal nematodes (roundworms) and some cestodes (tapeworms). 

### Mechanism of Action
The anthelmintic effects of mebendazole are primarily mediated through structural and metabolic disruption of the parasite.

*   **Tubulin Binding:** The drug binds with high affinity to parasite beta-tubulin (approximately 400 times more selectively than to human tubulin).
*   **Inhibition of Polymerization:** This binding inhibits microtubule polymerization within the parasite's cells.
*   **Metabolic Disruption:** Microtubule inhibition blocks critical metabolic processes, specifically halting glucose uptake and transport into the parasite. 
*   **Parasite Death:** Deprived of glucose and structural integrity, the affected parasites are slowly immobilized, die, and are ultimately expelled in the feces.

> [!warning] Diagram Alert
> flowchart showing mebendazole binding to beta tubulin leading to inhibition of microtubule polymerization and blocked glucose uptake resulting in parasite death

### Antimicrobial Spectrum and Clinical Uses
Mebendazole is highly effective as a first-line treatment for a variety of intestinal worm infestations. It is notably superior to [[albendazole]] in curing [[trichuriasis]] (whipworm infection).

**Primary Indications (Nematodes):**
*   Roundworms (*[[Ascaris lumbricoides]]*)
*   Hookworms (*[[Hookworm Infection\|Necator americanus]]*, *[[Ancylostoma duodenale]]*)
*   Pinworms / Threadworms (*[[Enterobius vermicularis]]*)
*   Whipworms (*[[Trichuris trichiura]]*)

**Secondary Indications:**
*   **Mixed worm infestations:** Highly effective in treating multiple simultaneous intestinal parasite infections.
*   **[[Trichinosis]]:** Caused by *[[Trichinella spiralis]]*, mebendazole expels the adult worms from the intestines, though its efficacy against larvae migrated to muscle tissue is uncertain.
*   **Hydatid disease:** Prolonged therapy can cause regression of hydatid cysts in the liver, though albendazole is generally preferred due to better tissue penetration.
*   **Cestodes:** Yields up to 75% cure rates in certain tapeworms, though *[[Hymenolepis nana]]* is relatively insensitive.

### Pharmacokinetics
The pharmacokinetic profile of mebendazole limits its systemic use but makes it ideal for intraluminal gastrointestinal infections. 

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Poorly absorbed from the gut (bioavailability ~10-22%) due to extensive first-pass metabolism. |
| **Effect of Food** | Absorption is significantly enhanced when administered with a fatty meal. |
| **Distribution** | Extensively bound to [[plasma proteins]]. |
| **Metabolism** | Metabolized heavily by the liver. Unlike albendazole, the metabolites of mebendazole are completely inactive. |

### Dosage and Administration
Mebendazole therapy is well tolerated, relatively cheap, and does not require fasting or purging prior to administration. The dosage for children above 2 years is identical to the adult dose, while children 1 to 2 years of age should receive half the adult dose.

| Indication | Recommended Dosage Regimen |
| :--- | :--- |
| **Pinworm (*Enterobius*)** | 100 mg as a single oral dose (often repeated after 2-3 weeks to prevent reinfection). |
| **Roundworm, Hookworm, Whipworm** | 100 mg twice daily for 3 days OR a single 500 mg dose. |
| **Trichinosis** | 200 mg twice daily for 4 days. |

*Note: Available formulations include 100 mg chewable tablets and 100 mg/5 ml oral suspension*.

### Adverse Effects and Contraindications
Mebendazole is generally very well tolerated, particularly during short-course therapies for intestinal nematodes. 

*   **Common (GI related):** Mild [[Chronic abdominal pain|abdominal pain]], nausea, vomiting, and [[diarrhoea]] can occur, particularly in cases of heavy infestation.
*   **Unusual Migration:** Starvation and slow death of parasites can occasionally provoke the expulsion of *Ascaris* from the mouth or nose.
*   **High-Dose/Prolonged Therapy:** Allergic reactions, [[Alopecia Areata|alopecia]] (loss of hair), and granulocytopenia have been reported with extended high-dose regimens. 
*   **Contraindications:** Due to demonstrated teratogenicity and embryotoxicity in animal studies, mebendazole is strongly contraindicated in pregnant women. 

### High-Yield Mnemonic

> **Mnemonic for Mebendazole Features: BEND**
> **B** – **B**eta-tubulin binding (Inhibits microtubule polymerization)
> **E** – **E**rratic absorption (Poor bioavailability, increased with fatty food)
> **N** – **N**ematode drug of choice (Roundworms, Pinworms, Hookworms, Whipworms)
> **D** – **D**o NOT use in pregnancy (Teratogenic)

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
