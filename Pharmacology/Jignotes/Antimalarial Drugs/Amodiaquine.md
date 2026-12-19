---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1166
---

# Amodiaquine

### Amodiaquine (AQ)

Amodiaquine is a highly effective antimalarial agent belonging to the 4-aminoquinoline derivatives. It is a close congener of [[chloroquine]] (CQ) but possesses distinct pharmacokinetic advantages and a specific toxicity profile that shapes its clinical use today, particularly in the era of Artemisinin-based Combination Therapy (ACT).

#### Classification and Chemistry
* **Drug Class:** 4-Aminoquinolines
* **Structural Feature:** Congener of chloroquine; shares a similar chemical backbone but is generally reported to be less bitter and slightly faster-acting. 

#### Mechanism of Action
The exact mechanism is nearly identical to that of chloroquine:
1. **Target:** Erythrocytic stage of the malarial parasite. It acts as a fast-acting erythrocytic schizontocide.
2. **Process:** It concentrates in the acidic digestive vacuole of the parasite. 
3. **Inhibition:** It prevents the polymerization of toxic haem (released from host [[hemoglobin]] digestion) into non-toxic hemozoin (malaria pigment).
4. **Cell Death:** The accumulation of free haem and the drug-haem complex damages parasite membranes, leading to the death of the [[Plasmodium]].

> [!warning] Diagram Alert
> Flowchart illustrating the accumulation of Amodiaquine in the parasitic digestive vacuole and the subsequent inhibition of haem polymerization to hemozoin

#### Pharmacokinetics
* **Absorption:** Rapidly absorbed after oral administration.
* **Metabolism:** Undergoes rapid and extensive hepatic metabolism.
* **Active Metabolite:** The parent drug has a very short half-life, but its primary metabolite is an equally potent antimalarial and has a highly prolonged half-life of **10 to 18 days**. 

#### Therapeutic Uses
* **Uncomplicated Malaria:** Highly effective for the treatment of uncomplicated [[Malaria|falciparum malaria]]. 
* **Efficacy in Resistance:** It remains effective in many geographic areas where chloroquine-resistant Plasmodium falciparum is prevalent.
* **Combination Therapy (ACT):** 
  * Mostly used as a fixed-dose combination with [[artesunate]] (known as **AS/AQ**).
  * This ACT regimen is a first-line treatment for uncomplicated falciparum malaria in many African countries and is approved for use in India regardless of the chloroquine-resistance status of the region.

#### Adverse Effects and Toxicity
While generally similar to chloroquine, amodiaquine presents some unique and severe side effects that strictly limit its use:
* **Common:** Pruritus (itching) is the most frequent complaint, though less severe than with CQ. Nausea and vomiting may also occur.
* **Severe (On prolonged use):**
  * **Hepatotoxicity**: Significant risk of liver damage.
  * **[[Agranulocytosis]]**: Severe depletion of white blood cells.
* **Specific Populations:**
  * **[[Neutropenia]]**: Particularly noted when used in children and in HIV patients receiving antiretroviral therapy.

#### Contraindications
* **[[Influenza#Chemoprophylaxis|Chemoprophylaxis]]:** Strictly **NOT recommended** for malaria prophylaxis due to the high risk of fatal agranulocytosis and severe hepatotoxicity upon prolonged administration.
* **HIV Patients:** Avoid or use with extreme caution in patients on antiretroviral therapy due to the exacerbated risk of neutropenia.

#### Dosage and Administration
| Parameter | Details |
| :--- | :--- |
| **Route** | Oral |
| **Dose (Acute Attack)** | 25–35 mg/kg body weight divided over 3 days |
| **Commercial Brands** | CAMOQUIN (200 mg tab), BASOQUIN (150 mg base/5 ml suspension) |
| **ACT Formulation** | Co-formulated as Artesunate-Amodiaquine (AS/AQ) |

#### 🧠 Mnemonic for Amodiaquine Features
Remember **"AQ FAILS"** to recall its clinical pearls:
* **A** - Agranulocytosis (Severe adverse effect)
* **Q** - **Q**uickly acts (Slightly faster acting than chloroquine)
* **F** - Falciparum malaria (Primary indication)
* **A** - Artesunate partner (Used as AS/AQ in ACT)
* **I** - **I**tching (Most common side effect)
* **L** - **L**iver toxicity (Hepatotoxicity)
* **S** - **S**hort half-life for parent drug (but metabolite is long-acting!)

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
