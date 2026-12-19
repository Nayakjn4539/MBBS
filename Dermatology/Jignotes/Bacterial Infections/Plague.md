---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 61
---

# Plague

## Etiology
*   **Causative Organism:** [[Yersinia pestis]], which is a pleomorphic, gram-negative bacillus.

## Epidemiology and Transmission
Human infection with Yersinia pestis is accidental and typically involves an interaction between the bacteria, wild rodents, and parasitic fleas.

*   **Animal Reservoirs:** Major hosts include rock squirrels, prairie dogs, chipmunks, marmots, skunks, deer mice, wood rats, rabbits, and hares. 
*   **Vectors:**
    *   *Traditional Vector:* [[Plague|Xenopsylla cheopis]] (the Oriental rat flea) is classically associated with human outbreaks.
    *   *US Sylvatic Plague Vectors:* Species such as *Diamanus montanus*, *Thrassis bacchi*, and *Opisocrostis hirsutus*.
    *   *Other Vectors:* The tropical rat mite (*Ornithonyssus bacoti*) is also known to transmit the disease.
*   **Modes of Human Transmission:**
    *   Contact with infected rodent fleas or infected rodents.
    *   Direct contact with infected exudates.
    *   Pneumonic spread (respiratory transmission).
    *   **Domestic Pet Risk:** Domestic dogs and cats can carry infected rodents into the home. Handling infected cats, or receiving bites and scratches from them, is an increasing risk factor—especially as residential areas expand into plague-endemic zones. 
*   **Geographic Distribution (US):** Since 1945, 89% of all cases in the United States have occurred in the Rocky Mountain states.

> [!warning] Diagram Alert
> flowchart showing the transmission cycle of Yersinia pestis from wild rodents to domestic pets and humans via flea vectors

> **Mnemonic:** To remember the key transmission components of Plague, think of **F**leas **P**ester **R**odents **C**onstantly:
> *   **F**leas (*Xenopsylla cheopis*, etc.)
> *   **P**lague (*Yersinia pestis*)
> *   **R**odents (Prairie dogs, squirrels, etc.)
> *   **C**ats/Canines (Domestic pets bringing it home)

## Clinical Manifestations
The disease presents in humans in three primary clinical forms: bubonic plague, [[pneumonic plague]], and septicemic plague. 

### 1. Bubonic Plague
*   Typically presents as the milder form of the disease.
*   **Systemic Symptoms:** General malaise and [[fever]].
*   **Hallmark Sign:** Pain or tenderness in the regional lymph nodes, which become enlarged. These are most frequently located in the inguinal region or axillary region.

### 2. Septicemic Plague
*   A severe infection characterized by profound systemic toxicity.
*   **Systemic Signs:** Marked prostration, [[shock]], and sometimes hemorrhagic phenomena.
*   **Gastrointestinal Symptoms:** Less commonly, patients experience [[Chronic abdominal pain|abdominal pain]], nausea, vomiting, and constipation that is subsequently followed by [[Epidemiology & control of acute diarrheal disease\|diarrhea]].
*   **Cutaneous Manifestations:** Can present with a generalized macular erythema and petechiae. Rarely, patients may develop vesicular skin lesions and pustular skin lesions.

### 3. Pneumonic Plague
*   A recognized severe clinical form that can also facilitate person-to-person pneumonic spread. 

## Summary of Clinical Findings

| Clinical Form | Systemic Findings | Dermatological & Local Findings |
|---|---|---|
| **Bubonic Plague** | Fever, malaise | Painful, tender enlargement of regional lymph nodes (usually inguinal or axillary) |
| **Septicemic Plague** | Prostration, shock, toxicity, GI distress | Hemorrhagic phenomena, petechiae, macular erythema, rare vesicles/pustules |
| **Pneumonic Plague** | Respiratory illness | Capable of respiratory droplet transmission |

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
