---
status: pending
tags:
subject: Forensic Medicine
topic: Hallucinogens
up: 258.4
Date: 2026-06-12
Time: 09:21
video link:
---
### **Mescaline**
**Mescaline** is a principal natural _hallucinogenic (psychedelic/psychotomimetic)_ alkaloid belonging to the class of _phenylethylamine_ derivatives.

#### **Source and Preparation**
- **Botanical Source:** It is derived from the **peyote** cactus (_Lophophora williamsii_), a small, bluish-green, spineless cactus that thrives in the dry and rocky regions of the southwestern United States and northern Mexico.
- **Preparation:** The round, fleshy tops of the cactus are sliced off and dried to create what are commonly referred to as **"peyote buttons"** or **"mescal buttons"**.
- **Content:** Each dried button contains the equivalent of approximately **45 mg of mescaline**.

#### **Toxicokinetics & Intoxicating Dose**
- **Absorption:** It is rapidly absorbed upon oral ingestion.
- **Hallucinatory Dose:** Ingestion of **6 to 12 mescal buttons** is required to induce a full hallucinatory experience.
- **Duration:** The psychotropic and systemic symptoms usually resolve in about **12 hours** after ingestion.

---

#### **Clinical Features (Phases of Intoxication)**
The clinical toxicity of mescaline progresses through three distinct, time-dependent phases.

_Mnemonic to remember the clinical progression:_ **G**et **S**uper **T**rippy!

- **G** = **G**astrointestinal distress
- **S** = **S**ympathomimetic effects
- **T** = **T**ripping (Sensory manifestations)

|Phase|Time of Onset|Clinical Signs & Symptoms|
|:--|:--|:--|
|**Phase 1: Gastrointestinal (GI) Distress**|30 to 60 minutes|Severe nausea, characteristic severe vomiting, and occasionally diarrhea.|
|**Phase 2: Sympathomimetic Effects**|1 to 2 hours|Mydriasis (dilated pupils), tachycardia, hypertension, profuse sweating, and tremors.|
|**Phase 3: Sensory Manifestations**|4 to 6 hours|Vivid visual hallucinations, emotional lability, severe anxiety, and panic reactions. Patients experience a profound alteration of environmental awareness and space-time distortion.|

---

#### **Complications & Cause of Death**
- **Direct Toxicity:** Direct fatal physiological toxicity is extremely rare. While mescaline use is often accompanied by severe vomiting, serious systemic medical problems have not been widely reported.
- **Indirect Fatalities:** As with all psychoactive and hallucinogenic substances, deaths primarily occur secondary to **drug-induced disorientation and confusion**, leading to fatal accidents, traumatic injuries, or reckless behavior driven by hallucinations.
- **Flash-back Phenomenon:** Days, weeks, or even months after ingestion, the user may experience a spontaneous recurrence of the emotional and psychological aspects of the "trip" in a drug-free state. This delayed symptom can lead to eccentric behavior, suicide, or even homicide.

#### **Medicolegal Aspects**
- **Legal Categorization:** In India, it is classified as a psychotropic substance, and its illicit possession, sale, and use are punishable under the **Narcotic Drugs and Psychotropic Substances (NDPS) Act, 1985**.
- **Precursor Chemical:** Mescaline is a structural precursor for several other potent psychoactive designer compounds, including MDMA (Ecstasy).
- **Religious Use:** Historically and culturally, mescal buttons are legally used by some Native American churches in their traditional religious ceremonies.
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
