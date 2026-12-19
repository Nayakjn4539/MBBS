---
status: pending
tags: []
subject: Dermatology
topic: Sexually Transmitted Infections
up: 113
---

# Chlamydial Infections

### Etiology and Microbiology

Chlamydial infections are caused by the obligate intracellular bacteria of the genus Chlamydia. There are two primary species: [[Chlamydia trachomatis]] and [[Chlamydia psittaci]], which share a major common antigen but present with numerous distinct serotypes. In the context of sexually transmitted infections (STIs), Chlamydia trachomatis is the exclusive human pathogen.

| Pathogenic Organism | Serovars   | Associated Clinical Conditions                                                                                                                                                                                |
| :------------------ | :--------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **C. trachomatis**  | D–K        | Nongonococcal urethritis, `cervicitis, `epididymitis, [[proctitis]], `endometritis, [[salpingitis]], [[Chlamydial Conjunctivitis#Inclusion Conjunctivitis\|inclusion conjunctivitis]], neonatal pneumonia |
| **C. trachomatis**  | L1, L2, L3 | [[Lymphogranuloma venereum]] (LGV)                                                                                                                                                                            |

### Uncomplicated Chlamydial Genital Tract Infections (Serovars D–K)

In developed countries, chlamydial infections are more common than gonococcal genital tract infections.

**Clinical Features:**

- **Asymptomatic Presentation:** Approximately 50% of infected patients are completely asymptomatic, making them unrecognized reservoirs for transmission.
- **Symptomatic Presentation:** When symptomatic, patients typically present with a scanty or profuse `mucoid discharge.
- **Systemic Spread:** If left untreated, the ascending infection can lead to `epididymitis` in men and `salpingitis` or `endometritis` in women, carrying a high risk of subsequent infertility.

### Lymphogranuloma Venereum (LGV) (Serovars L1–L3)

`Lymphogranuloma venereum` is an invasive, systemic STI with a specific tropism for the `genital lymphatics. The incubation period is typically 3 to 30 days.

**Clinical Stages:**

1.  **Primary Stage:** Characterized by a single, painless, herpetiform, and transient genital ulcer. Because the ulcer is painless and heals rapidly, it is often not noticed by the patient.
2.  **Secondary Stage (Inguinal Syndrome):** The most common presenting feature is the acute, painful enlargement of the inguinal, femoral, and occasionally external iliac [[lymph nodes]].
    - Groove sign of Greenblatt: A pathognomonic clinical sign where enlarged inguinal and femoral lymph nodes are separated by the tight inguinal ligament, creating a visible "groove".
    - The inflamed lymph nodes frequently form fluctuant `buboes.
3.  **Tertiary Stage:** Severe lymphatic destruction and chronic inflammation lead to:
    - `Genital elephantiasis: Massive swelling of the genitalia.
    - `Esthiomene: A destructive condition in females comprising genital elephantiasis combined with chronic, phagedenic ulcerations.
    - Genito-anorectal syndrome: Hyperplastic and ulcerative changes in the rectal and perianal mucosa.

> **Mnemonic for LGV**:
> **L** - **L1, L2, L3** serovars.
> **G** - **Groove sign** of Greenblatt.
> **V** - **Vast** swelling (Genital elephantiasis / Buboes).

> [!warning] Diagram Alert
> flow chart differentiating the three clinical stages of lymphogranuloma venereum and their hallmark physical findings

### Diagnosis and Investigations

Confirming a chlamydial infection requires specific laboratory modalities due to the intracellular nature of the organism:

- **Nucleic acid amplification tests (NAAT):** The current diagnostic gold standard. It is highly sensitive and can identify _C. trachomatis_ from various samples including first-void urine, urethral, rectal, and ulcer swabs, as well as `bubo aspirates and `biopsy specimens.
- **`Microhemagglutination inhibition assays:** Useful to confirm the diagnosis and specifically identify the strain/serovar involved.
- **Complement fixation test (CFT):** Simple and feasible in resource-poor locales. Antibodies become detectable approximately 4 weeks after the onset of the illness. A titer of 1:64 or higher is highly suggestive of active infection.

### Treatment and Management

Treatment regimens differ drastically based on the serovar and depth of the clinical syndrome.

**For Uncomplicated Genital Infections (Serovars D–K):**

- [[Azithromycin]]: 1 g given as a single oral dose (SOD).
- _Alternative:_ [[Doxycycline]]: 100 mg orally twice daily for 7 days.
- _Alternative:_ [[Antibacterials that Cause misreading of m-RNA|Tetracycline]]: 500 mg orally four times a day for 7 days.

**For Lymphogranuloma Venereum (Serovars L1–L3):**

- `Doxycycline`: 100 mg orally twice daily for an extended duration of 21 days.
- _Alternative:_ `Erythromycin base: 2 g daily (in divided doses) for 21 days.
- _Alternative:_ `Tetracycline`: 2 g daily (in divided doses) for 14 to 21 days.
- **Aspiration of Buboes:** Fluctuant `buboes` should be aspirated using a wide-bore needle through healthy, non-dependent, adjacent skin to prevent spontaneous rupture and sinus tract formation. Surgical incision and drainage are contraindicated.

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
