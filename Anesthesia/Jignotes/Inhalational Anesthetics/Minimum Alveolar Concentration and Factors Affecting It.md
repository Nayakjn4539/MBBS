---
status: pending
tags: []
subject: Anesthesia
topic: Inhalational Anesthetics
up: 107
---

# Minimum Alveolar Concentration and Factors Affecting It

# Minimum Alveolar Concentration (MAC)

**Minimum Alveolar Concentration (MAC)** is defined as the alveolar concentration of an inhaled anesthetic at 1 atmosphere of pressure that prevents skeletal muscle movement in response to a standardized noxious stimulus (such as a surgical incision) in 50% of patients. 

Because the alveolar partial pressure of an anesthetic equilibrates with the blood and the brain, MAC serves as a highly reliable, standardized surrogate measure for the partial pressure of the anesthetic in the central nervous system. 

MAC essentially represents the **Median Effective Dose (ED50)** for inhalational anesthetics. It is the universal standard used to compare the relative potencies of different volatile agents. 

### The Meyer-Overton Rule & Potency
The *Meyer-Overton Rule* states that the anesthetic potency of an inhalational agent is directly proportional to its lipid solubility. Because a highly lipid-soluble agent requires a lower concentration to achieve anesthesia, **MAC is inversely proportional to lipid solubility and potency**. 
*   **Lowest MAC = Highest Potency** (e.g., Methoxyflurane, Halothane).
*   **Highest MAC = Lowest Potency** (e.g., Nitrous Oxide, Desflurane).

***

# Variations of MAC

While the standard MAC represents the ED50 for immobility, anesthesiologists use several other MAC multiples as clinical endpoints:

*   **MAC-Awake (0.3 to 0.4 MAC):** The concentration at which 50% of patients will open their eyes or respond to verbal commands. It represents the threshold for unconsciousness and amnesia.
*   **MAC95 (1.2 to 1.3 MAC):** The concentration required to prevent movement in 95% of patients. This is a more practical target for surgical anesthesia than the standard MAC50.
*   **MAC-BAR (1.3 to 1.6 MAC):** The concentration required to Blunt Autonomic Responses (BAR), such as tachycardia and hypertension, to surgical incision in 50% of patients. 

**The Additivity of MAC:** MAC values for different volatile anesthetics are roughly additive. For example, administering 0.5 MAC of Nitrous Oxide along with 0.5 MAC of Isoflurane produces a combined effect equal to 1.0 MAC of a single agent.

***

# Standard MAC Values

| Anesthetic Agent | MAC (% of 1 Atmosphere) | Potency Level |
| :--- | :--- | :--- |
| **Nitrous Oxide (N2O)** | 104% to 105% | Least Potent (Requires hyperbaric conditions for 1.0 MAC) |
| **Desflurane** | 6.0% to 7.25% | Low Potency |
| **Sevoflurane** | 1.85% to 2.10% | Moderate Potency |
| **Enflurane** | 1.63% to 1.68% | Moderate Potency |
| **Isoflurane** | 1.15% to 1.20% | Moderate Potency |
| **Halothane** | 0.74% to 0.76% | High Potency |
| **Methoxyflurane** | 0.16% | Highest Potency (Rarely used due to nephrotoxicity) |

*(Note: Xenon is a noble gas with a MAC of 71%, making it more potent than N2O, though expensive and rarely used.)*

***

# Factors Affecting MAC

Certain physiological states, drugs, and metabolic changes can shift the anesthetic requirement. 

*Mnemonic to remember factors that INCREASE MAC:* **CHIRP**
**C**hronic alcohol abuse, **H**yperthermia / **H**ypernatremia, **I**nfants, **R**ed hair, **P**harmacology (stimulants).

### 1. Factors that INCREASE MAC (Require MORE Anesthetic)
When MAC is increased, the patient is more resistant to the anesthetic, requiring higher concentrations to achieve surgical immobility.

*   **Age (Infants):** MAC peaks at **6 months of age**, making it the highest across the lifespan. *(Exception: Sevoflurane has the same MAC in neonates and infants.)*
*   **Hyperthermia:** MAC increases as body temperature rises, up to a threshold of 42°C (above which proteins begin to denature).
*   **Electrolytes (Hypernatremia):** Elevated sodium levels in the cerebrospinal fluid increase neuronal excitability, thereby increasing MAC.
*   **Chronic Alcohol Abuse:** Chronic exposure induces cross-tolerance via enzyme induction and CNS receptor up-regulation.
*   **Sympathomimetic Drugs:** Acute use of stimulants such as cocaine, ephedrine, and amphetamines increases central catecholamines, raising the anesthetic requirement.
*   **Red Hair:** A mutation in the melanocortin-1 receptor (MC1R) is associated with an increased anesthetic requirement.

### 2. Factors that DECREASE MAC (Require LESS Anesthetic)
When MAC is decreased, the patient is more sensitive to the anesthetic, meaning lower concentrations are sufficient.

*   **Advancing Age:** MAC progressively declines by **6% to 7% per decade** after age 40.
*   **Hypothermia:** As central temperature drops, CNS metabolism slows and gas solubility increases, requiring significantly less anesthetic.
*   **Pregnancy:** Hormonal changes (e.g., elevated progesterone) and increased endogenous endorphins make nerves highly sensitive. MAC decreases by up to 30-40% at term. *(It returns to baseline 72 hours postpartum.)*
*   **Electrolyte Disturbances:** Hyponatremia, hypercalcemia, and hypermagnesemia all depress central neuronal excitability, decreasing MAC.
*   **Hypoxia and Hypercarbia:** Severe hypoxemia (PaO2 < 40 mmHg) and severe hypercapnia (PaCO2 > 95 mmHg) depress the CNS.
*   **Severe Anemia:** Hemoglobin levels < 5 g/dL cause tissue hypoxia, lowering the MAC.
*   **Acute Alcohol Intoxication:** Unlike chronic abuse, acute intoxication adds a synergistic depressant effect, sharply reducing MAC.
*   **Polypharmacy (CNS Depressants):** Co-administration of Opioids, Benzodiazepines, Barbiturates, Propofol, Ketamine, Alpha-2 Agonists (Clonidine, Dexmedetomidine), and Local Anesthetics (except cocaine) reliably lower MAC via synergistic CNS depression. 
*   **Other Medications:** Lithium and verapamil have also been shown to decrease MAC.

### 3. Factors with NO EFFECT on MAC
It is frequently tested to know what *does not* alter the MAC requirement. The following variables do NOT change the alveolar partial pressure required for anesthesia:

*   **Duration of Anesthesia:** MAC remains constant whether the surgery is 1 hour or 10 hours long.
*   **Gender/Sex:** Males and females have identical baseline MAC requirements.
*   **Obesity:** Body mass index does not increase or decrease MAC.
*   **Thyroid Disorders:** Neither hyperthyroidism nor hypothyroidism alters MAC. *(Note: Hyperthyroidism may increase cardiac output, which slows the rate of induction by carrying away the agent from the alveoli faster, but it does not change the actual MAC threshold in the brain)*.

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
