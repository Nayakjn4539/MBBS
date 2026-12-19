---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1373
---
# Fungicides

Please note: Detailed classification, mechanisms, and clinical manifestations of specific fungicides are not from the provided sources. The sources only define [[pesticides]] as chemicals used against fungi, and describe the toxicity of organic mercury, which has historically been utilized as an agricultural fungicide. I recommend independently verifying the outside information below.

### Overview of Fungicides
Fungicides are a diverse group of biocidal chemical compounds used in agriculture and industry to kill or inhibit the growth of parasitic fungi or their spores. While generally less toxic to humans compared to [[insecticides]], accidental or intentional ingestion, as well as chronic occupational exposure, can lead to significant environmental toxicity and [[poisoning]].

> [!warning] Diagram Alert
> Flowchart categorizing the major classes of agricultural fungicides and their primary toxicological target organs in humans

### Major Classes of Fungicides and Toxicity Profiles

#### 1. Dithiocarbamates
*Examples:* Thiram, Ziram, Maneb, Mancozeb
*   **Mechanism of Toxicity:** Cause irritant effects on mucous membranes. Systemically, they are metabolized into carbon disulfide and inhibit the enzyme aldehyde dehydrogenase.
*   **Clinical Features:**
    *   **Local:** Contact dermatitis, conjunctivitis, rhinitis.
    *   **Systemic:** If co-ingested with alcohol, produces a severe disulfiram-like reaction (flushing, headache, nausea, vomiting, sweating, tachycardia, hypotension).
    *   **Chronic Exposure:** Associated with parkinsonian-like symptoms (specifically Maneb, which contains manganese).
*   **Management:**
    *   Supportive care and cutaneous decontamination.
    *   Strict avoidance of [[Alcohol - Acute and Chronic|ethanol]].

#### 2. Pentachlorophenol (PCP) and Substituted Benzenes
*Examples:* Pentachlorophenol, Hexachlorobenzene
*   **Mechanism of Toxicity (PCP):** Potent uncoupler of [[Oxidative Phosphorylation|oxidative phosphorylation]] in mitochondria, leading to failure of ATP synthesis and massive release of heat energy.
*   **Clinical Features (PCP Toxicity):**
    *   Profound [[hyperthermia]] (often fatal).
    *   Profuse sweating, tachycardia, tachypnea.
    *   Metabolic acidosis, muscle rigidity, spasms, and coma.
*   **Management:**
    *   Rapid external cooling (ice packs, cooling blankets).
    *   Supportive care for fluid and electrolyte balance.
    *   *Contraindication:* DO NOT use [[Aspirin (Acetyl Salicylic Acid)|salicylates]] (e.g., [[aspirin]]) for fever, as they also uncouple oxidative phosphorylation and will drastically worsen the toxicity.
*   **Mnemonic:**
    *   **PCP** = **P**anting, **C**ooking, **P**erspiring (Tachypnea, Hyperthermia, Sweating).

#### 3. Phthalimides
*Examples:* Captan, Folpet
*   **Mechanism of Toxicity:** Structurally similar to [[thalidomide]]. Primarily act as localized irritants.
*   **Clinical Features:** Mild toxicity in humans. Causes allergic dermatitis, eye irritation, and respiratory tract irritation if inhaled.
*   **Management:** Symptomatic and supportive (wash exposed skin, flush eyes).

#### 4. Organomercury Compounds
*Historically used heavily as seed dressings (fungicides), leading to major environmental disasters (e.g., Minamata disease).*
*   **Mechanism of Toxicity:** Organic mercury (e.g., methylmercury) binds to sulfhydryl groups of enzymes, disrupting cellular function. It highly targets the [[central nervous system]] (CNS) because it easily crosses the Blood-Brain Barrier.
*   **Clinical Features:**
    *   **Neurological:** Visual disturbances (constriction of visual fields), ataxia, hearing loss, slurring of speech, muscle tremor, paresthesia, fatigue, memory loss, and cognitive deficits.
    *   **Teratogenicity:** The developing fetal nervous system exhibits increased sensitivity to methylmercury. In utero exposure causes severe [[Somatotropes|intellectual disability]] and neuromuscular deficits, even if the mother is asymptomatic.
    *   Severe exposure leads to paralysis and death.
*   **Management & Chelating Agents:**
    *   Chelation therapy is generally less effective for organic mercury compared to inorganic mercury, but derivatives may be used to increase excretion.
    *   [[Succimer]] (DMSA) or Unithiol (DMPS) can be utilized.

#### 5. Copper-Based Fungicides
*Examples:* Bordeaux mixture (Copper sulfate and calcium hydroxide).
*   **Mechanism of Toxicity:** Direct mucosal irritation and systemic copper toxicity.
*   **Clinical Features:**
    *   Blue-green emesis (classic sign).
    *   Severe gastroenteritis, hemorrhagic diarrhea.
    *   Intravascular hemolysis, hepatic necrosis, and acute renal failure in severe cases.
*   **Management & Chelating Agents:**
    *   Penicillamine or [[Dimercaprol]] (BAL) are the specific [[chelating agents]] of choice for severe copper poisoning.

### General Management of Fungicide Poisoning
Treatment of fungicide exposure largely revolves around the universal protocols for toxicological emergencies:
1.  **Decontamination:** Remove contaminated clothing. Wash skin vigorously with soap and water. Perform eye irrigation if indicated.
2.  **Gastrointestinal Decontamination:** [[Gastric lavage]] may be considered if presented early after large ingestions. Administer activated charcoal to bind unabsorbed toxins in the GI tract.
3.  **Supportive Therapy:** Maintain airway, breathing, and circulation (the ABCs). Provide IV fluids for hypotension, [[benzodiazepines]] for seizures, and correction of acid-base imbalances.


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
