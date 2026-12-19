---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1382
---

# Deferasirox

*Please note that this information is not from my sources and you may want to independently verify that information. The provided sources discuss related [[chelating agents]] such as deferoxamine, [[dimercaprol]], and [[deferiprone]], but I have utilized external medical knowledge to fulfill your query comprehensively regarding Deferasirox.*

### Overview and Mechanism of Action
Deferasirox is a highly effective, orally active chelating agent specifically designed for the management of chronic iron toxicity and iron overload. 
*   **Mechanism:** It acts by binding to free iron in the bloodstream with high affinity. It forms a stable, tridentate complex with [[iron]] in a 2:1 ratio (two molecules of Deferasirox bind to one atom of iron).
*   **Clearance:** Once the iron-chelator complex is formed, it prevents iron from participating in reactive oxygen species generation and causing [[oxidative damage]] to tissues. The complex is predominantly eliminated via biliary excretion into the feces.

> [!warning] Diagram Alert
> mechanism of action of deferasirox binding to free iron in the bloodstream and promoting fecal excretion

### Clinical Indications
Deferasirox is primarily utilized for conditions requiring long-term iron chelation therapy:
*   **Transfusional iron overload:** Secondary to frequent blood transfusions in patients with thalassemia major, [[Sickle Cell Anemia|sickle cell anemia]], and myelodysplastic syndromes.
*   **Non-transfusion-dependent thalassemia:** For patients who accumulate excess iron due to increased gastrointestinal iron absorption despite not receiving regular blood transfusions.

### Pharmacokinetics
*   **Route:** Administered orally (available as dispersible tablets or film-coated tablets), offering a major compliance advantage over parenteral alternatives.
*   **Absorption:** Well-absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Metabolism:** Undergoes extensive glucuronidation in the liver via uridine diphosphate glucuronosyltransferase (UGT) enzymes.
*   **Excretion:** Primarily excreted in the feces via the biliary route, with a minor fraction eliminated via the kidneys.

### Adverse Effects and Toxicity
While generally well-tolerated and preferred for its convenience, Deferasirox carries risks of significant end-organ toxicity:
1.  **Gastrointestinal distress:** Nausea, vomiting, abdominal pain, and diarrhea are the most common early side effects.
2.  **Nephrotoxicity:** Dose-dependent increases in serum creatinine can occur, which can occasionally progress to [[acute renal failure]].
3.  **Hepatotoxicity:** Elevations in hepatic transaminases are frequently observed; rare but severe cases of hepatic failure have been reported.
4.  **Special Senses:** Similar to the toxicity profile of deferoxamine, there is a risk of neurotoxicity affecting the senses, specifically auditory disturbances (hearing loss) and visual disturbances (cataracts, macular changes).
5.  **Skin rashes:** These can range from mild maculopapular eruptions to severe [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]].

> **Mnemonic for Deferasirox Toxicity:**
> To remember the major side effects, think **"FE-rasi-ROX your organs"**
> **R** - **Renal toxicity** (monitor creatinine clearance)
> **O** - **Ocular & Otic toxicity** (monitor for visual and auditory changes)
> **X** - **eXtra liver enzymes** (monitor for hepatotoxicity)

### Monitoring Parameters
Due to its adverse effect profile, strict routine monitoring is mandatory during therapy:
*   **Baseline and Monthly:** Serum creatinine, creatinine clearance, and [[liver function tests]] (LFTs).
*   **Iron Stores:** Monthly serum ferritin levels to assess efficacy and avoid over-chelation.
*   **Annual:** [[Audiometry]] and ophthalmologic examinations.

### Comparison of Major Iron Chelators
While Deferasirox acts orally, it is important to contrast its profile with other known iron chelators used in the management of heavy metal poisoning and iron toxicity.

| Feature | Deferasirox | Deferoxamine | Deferiprone |
| :--- | :--- | :--- | :--- |
| **Route of Administration** | Oral | Intravenous (IV) / Subcutaneous (SC) | Oral |
| **Primary Excretion** | Feces | Urine | Urine |
| **Major Toxicities** | Nephrotoxicity, Hepatotoxicity, GI upset | Allergic reactions (anaphylaxis), neurotoxicity (visual/auditory changes), "pulmonary syndrome" at high doses | [[Agranulocytosis]], [[Neutropenia]], Arthropathy |
| **Patient Compliance** | High (Once-daily oral tablet) | Low (Requires prolonged pump infusions) | Moderate (Requires thrice-daily dosing) |
| **Contraindications** | Severe renal impairment, Severe hepatic impairment | Renal insufficiency, Anuria | Previous history of agranulocytosis |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
