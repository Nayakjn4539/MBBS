---
status: pending
tags:
subject: Forensic Medicine
topic: Hallucinogens
up: 258.3
Date: 2026-06-12
Time: 09:21
video link:
---
# N,N-Dimethyltryptamine (DMT)

**N,N-Dimethyltryptamine (DMT)** is a potent, naturally occurring indole alkaloid derivative with powerful _hallucinogenic_ and _psychedelic_ properties. It is structurally analogous to the hallucinogen psilocin and falls under the category of **True Hallucinogens**.

### Sources & Botanical Origin

DMT is extracted from the seeds and leaves of certain South American plants and legumes:

- _Piptadenia peregrina_
- _Virola calophylla_
- _Mucuna pruriens_ (a tropical legume)

### Toxicokinetics & Routes of Administration
- **Absorption:** DMT is strictly **not absorbed from the gastrointestinal (GI) tract**.
- **Routes of Intake:** To achieve its effects, it must be snorted, smoked, or injected intravenously/intramuscularly.
- **Onset:** Virtually _instantaneous_.
- **Duration:** Extremely short-acting. The clinical effects peak within **2 minutes** after injection and completely resolve within **20 to 30 minutes**.
- **Street Name:** Because of its explosive onset and very short duration, it has earned the popular street moniker **"Businessman's trip"**.

### Clinical Features (Toxidrome)
The clinical manifestations are abrupt and severe, divided into sensory/psychological and physical/autonomic effects:

**1. Psychological/Sensory Effects:**
- Vivid visual hallucinations and auditory phenomena.
- Extreme shifts in mood.
- Profound bodily dissociation (the user feels completely detached from their physical body).

**2. Physical & Autonomic Effects:**
- _Ocular:_ **Mydriasis** (dilated pupils).
- _Cardiovascular:_ **Tachycardia** and **Hypertension**.
- _Systemic:_ **Hyperthermia** (raised body temperature).

> **💡 EXAM MNEMONIC: "DMT TRIP"**
> - **D** – **D**issociation (Bodily) / **D**ark room for treatment
> - **M** – **M**ydriasis / _Mucuna pruriens_ (Source)
> - **T** – **T**achycardia & Temperature (Hyperthermia)
> - **T** – **T**wenty-minute duration (Businessman's trip)
> - **R** – **R**oute is purely non-GI (Smoked/Snorted/Injected)
> - **I** – **I**nstantaneous onset
> - **P** – **P**henothiazines are strictly contraindicated!

### Treatment & Management
Management is primarily supportive and conservative due to the drug's rapid clearance and short half-life.
- **"Talking Down" Therapy:** The primary non-pharmacological intervention. The patient must be reassured and "talked down" in a quiet, dark, and non-stimulating room.
- **Symptomatic Measures:** Vitals must be monitored to control tachycardia and hyperthermia.
- **🚨 CRITICAL CONTRAINDICATION:** **Phenothiazines** (e.g., chlorpromazine) _must be avoided_ when treating DMT-induced agitation, as they significantly increase the danger of precipitating convulsions.

### Medicolegal Aspects
- **Regulatory Act:** DMT is legally classified as a **psychotropic substance**. Its production, possession, transport, and consumption are strictly regulated under the **Narcotic Drugs and Psychotropic Substances (NDPS) Act, 1985**.
- **Criminal Use:** If DMT or a similar hallucinogen is used to maliciously stupefy an individual to facilitate a crime (like robbery or sexual assault), the perpetrator is punishable under **Section 328 of the Bharatiya Nyaya Sanhita (BNS)** (formerly Section 328 IPC). Punishment includes imprisonment up to 10 years and a fine.
- **Abuse Pattern:** It is primarily abused as a "designer drug" or "club drug" for its mind-altering properties, often abused alongside ecstasy (MDMA), LSD, or other phenylethylamines.

### Autopsy Findings
Death directly attributable to pure DMT toxicity is exceedingly rare. Fatalities usually arise from secondary trauma (e.g., jumping from heights due to delusions of invulnerability/flight) or mixed-drug toxicity. If an autopsy is performed, findings are generally non-specific:
- General visceral congestion and signs of terminal asphyxia/cardiac arrest.
- Puncture marks, bruising, or "tracks" over superficial veins if the intravenous route was used.
- Toxicological screening of blood or urine using High-Performance Liquid Chromatography (HPLC) or Gas Chromatography-Mass Spectrometry (GC-MS) is required for definitive confirmation.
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
