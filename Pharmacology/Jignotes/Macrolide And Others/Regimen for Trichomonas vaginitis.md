---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1020
---
### Regimen for Trichomonas Vaginitis

[[Trichomoniasis]] is a common sexually transmitted disease caused by the micro-aerophilic flagellate protozoan **[[Trichomonas vaginalis]]**. It predominantly presents as [[Vulvovahinitis#Vulvovaginitis|vulvovaginitis]] with a characteristic foul-smelling, greenish, frothy vaginal discharge. 

Because the organism often infects the [[urethra]] and paraurethral glands where topical agents cannot reach effectively, **systemic oral therapy is the mainstay of treatment**.

#### 1. First-Line Pharmacological Therapy (Systemic)
The drugs of choice belong to the [[Nitroimidazoles]] class. They provide cure rates exceeding 90%.

| Drug Name | Preferred Regimen | Alternative Regimen | Clinical Notes |
| :--- | :--- | :--- | :--- |
| **[[Metronidazole]]** | **2 g orally as a single dose** | 400 mg or 500 mg orally 3 times daily (TDS) for 7-10 days | The gold standard. A single dose achieves excellent compliance. |
| **[[Tinidazole]]** | **2 g orally as a single dose** | Not typically used as a multi-day regimen | Has a longer half-life ($t_{1/2}$) and better tolerability (less metallic taste and GI upset) than Metronidazole. |
| **[[Secnidazole]]** | **2 g orally as a single dose** | - | Similar efficacy to Tinidazole; offers convenient single-dose administration. |

#### 2. Key Principles in Management
* **Simultaneous Partner Treatment:** It is absolutely essential to treat the sexual partner(s) simultaneously with the same 2 g single-dose regimen (e.g., Metronidazole or Tinidazole), even if they are asymptomatic. This prevents the "ping-pong" reinfection cycle.
* **Avoidance of Alcohol:** Patients must be strictly counseled to avoid alcohol during therapy and for 3 days afterward to prevent a severe **Disulfiram-like reaction** (manifesting as flushing, headache, nausea, vomiting, and abdominal cramps).
* **Pregnancy:** While Metronidazole is generally considered safe, its use during the first trimester of pregnancy is historically cautioned against; however, untreated Trichomoniasis can cause premature rupture of membranes. Use must be carefully weighed by the physician. 

#### 3. Management of Refractory or Resistant Cases
Treatment failures are increasingly common due to metronidazole-resistant strains of *Trichomonas vaginalis*. If a patient fails the initial single-dose therapy:
1. **Repeat Systemic Therapy:** Administer a second **2 g dose** of Metronidazole or Tinidazole to both the patient and their sexual partner.
2. **Extended Duration/Higher Dose:** Increase the systemic dose or change to a 7-day extended course if single-dose retreatment fails.
3. **Intravaginal Therapy (Adjunctive):** Local application can be added for persistent or refractory cases:
   * **Metronidazole vaginal suppository**: 500 mg to 1000 mg vaginally.
   * **Iodoquinol / Quinodochlor**: 200 mg intravaginally for 2 weeks.
   * **Povidone-iodine vaginal inserts**: 400 mg daily for 2 weeks.
4. **Alternative Agents:** **[[Nitazoxanide]]**, a broad-spectrum antiparasitic, has demonstrated activity against *Trichomonas vaginalis* and may be considered in highly resistant cases.

#### 4. Syndromic Management (NACO Guidelines)
In resource-limited settings (like India's National AIDS Control Organization guidelines), a patient presenting with Vaginal Discharge Syndrome is treated empirically using pre-packaged kits to cover multiple pathogens at once (e.g., covering both fungal elements and trichomonas/bacterial vaginosis).
* **Treatment Kit:** Contains a combination of an antifungal (e.g., [[Fluconazole]] 150 mg single dose) and an antiprotozoal (e.g., Secnidazole 2 g single dose) to be taken under direct observation (DOTS).

> [!warning] Diagram Alert
> Life cycle and transmission pathway of Trichomonas vaginalis highlighting the sites of action for nitroimidazole drugs

#### Mnemonic for Trichomonas Management
Remember the word **T R I C H**:
* **T** - **Tinidazole** or Metronidazole (Nitroimidazoles are the Drug of Choice).
* **R** - **Re-infection** is prevented ONLY if the sexual partner is treated.
* **I** - **Intravaginal** povidone-iodine or suppositories for refractory cases.
* **C** - **Concurrent** alcohol is absolutely contraindicated (Disulfiram-like reaction).
* **H** - **High-dose** single therapy (2 g oral) is the preferred standard.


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
