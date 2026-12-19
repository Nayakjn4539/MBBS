---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1207
---

# Drugs for Giardiasis

### [[Giardiasis]] Overview
*   **Causative Agent:** Giardia intestinalis (also known as [[Giardia lamblia]] or Giardia duodenalis).
*   **Transmission:** Contaminated water, fecal-oral route. Highly prevalent in children, particularly in day-care centers, and among travelers.
*   **Clinical Presentation:** Ranges from an asymptomatic carrier state to acute or chronic [[Epidemiology & control of acute diarrheal disease\|diarrhea]], malabsorption, and [[Chronic abdominal pain|abdominal pain]]. 

### Primary Therapy: [[Nitroimidazoles]]
The mainstay of therapy for giardiasis utilizes nitroimidazole derivatives, the same class of drugs used for [[amoebiasis]] and [[anaerobic bacterial infections]]. 

*   **[[Metronidazole]]**: The [[Drugs for Threadworm#Drug of Choice|drug of choice]] (DOC) for treating giardiasis. 
    *   **Mechanism of Action:** It is a prodrug that requires activation by anaerobic organisms. It undergoes reduction of its nitro group to form highly reactive cytotoxic intermediates that disrupt parasite DNA.
    *   **Dosing:** Standard treatment courses typically last 5 to 7 days.
*   **[[Tinidazole]]** and **[[Secnidazole]]**:
    *   Alternative nitroimidazoles with longer half-lives.
    *   Highly effective and often preferred due to the convenience of single-dose therapy or shorter treatment courses compared to metronidazole, which increases patient compliance.

### Alternative & Newer Agents: [[Nitazoxanide]]
Nitazoxanide is a highly significant alternative agent, particularly for pediatric patients and resistant strains.

*   **Class:** An oral, broad-spectrum antiparasitic agent structurally related to the anthelmintic drug [[niclosamide]].
*   **Indications:** FDA-approved for the treatment of giardiasis and cryptosporidiosis in children. It is highly effective against metronidazole-resistant giardiasis.
*   **Mechanism of Action:** It acts as a prodrug converted to its active form, tizoxanide. It interferes with the PFOR enzyme (pyruvate:ferredoxin oxidoreductase), which catalyzes an essential electron transfer reaction required for [[Blood Glucose Regulation|energy metabolism]] in anaerobic organisms.
*   **Dosing:** Typically 500 mg twice daily for 3 days.
*   **Adverse Effects:** Generally well-tolerated with mild and transient effects such as abdominal pain, nausea, headache, and dizziness.

> [!warning] Diagram Alert
> mechanism of action of nitazoxanide inhibiting the pyruvate ferredoxin oxidoreductase enzyme pathway in anaerobic protozoa

### Summary of Antigiardial Drugs

| Drug Class | Specific Drug | Key Features & Clinical Pearls |
| :--- | :--- | :--- |
| **Nitroimidazoles** | **Metronidazole** | Drug of choice; high efficacy; requires multi-day dosing; interacts heavily with alcohol causing a disulfiram-like reaction. |
| | **Tinidazole** | Similar efficacy to metronidazole but can be administered as a single dose; generally better tolerated. |
| | **Secnidazole** | Similar to tinidazole; used as a single higher dose. |
| **Thiazolides** | **Nitazoxanide** | Broad-spectrum; inhibits the PFOR enzyme; highly effective against metronidazole-resistant strains; a preferred agent in children. |

### Important Adverse Effects & Precautions of Nitroimidazoles

Because metronidazole is the most frequently prescribed drug for this condition, understanding its toxicity profile is high-yield for exams:

*   **Gastrointestinal:** Nausea, anorexia, abdominal pain, and a very characteristic metallic taste in the mouth.
*   **Neurological:** Headache, dizziness, [[vertigo]], and ataxia. Rarely, high intravenous doses can cause [[Inherited Peripheral Neuropathy|peripheral neuropathy]] or convulsions. 
*   **Drug Interactions:**
    *   Causes a severe disulfiram-like reaction if consumed with alcohol (flushing, tachycardia, nausea) due to the accumulation of acetaldehyde.
    *   As an inhibitor of hepatic enzymes, it can prolong the plasma half-life of other drugs like [[Warfarin Sodium|warfarin]].
*   **Contraindications:** Caution is advised in patients with severe hepatic disease or active neurological diseases. It is contraindicated in the first trimester of pregnancy due to potential mutagenic effects observed in some studies.

**Mnemonic for Metronidazole side effects:** **METRO**
*   **M**etallic taste / **M**utagenic (contraindicated in pregnancy)
*   **E**ncephalopathy (rare CNS toxicity / convulsions) / **E**thanol interaction (disulfiram-like reaction)
*   **T**errible GI upset (nausea, anorexia)
*   **R**ash / **R**ed-dark urine
*   **O**ral stomatitis / gl**O**ssitis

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
