---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 526
---

# Enterobiasis

**Definition and Etiology**
*   Caused by the nematode (roundworm) **[[Enterobius vermicularis]]**, commonly known as the **pinworm** or **threadworm**.
*   It is the most common helminthic infection in the United States and has a worldwide distribution.

**Habitat**
*   The adult **Enterobius vermicularis** primarily resides attached to the mucosa of the large intestine. 
*   Specific anatomical sites include the **cecum**, **appendix**, and adjacent portions of the colon.

**Morphology**
*   **Adult Worms**: Small, white, thread-like worms.
*   **Eggs**:
    *   **Shape**: **Plano-convex** (flattened on one side, convex on the other).
    *   **Appearance**: Colorless, **non-bile stained** with a thin, hyaline, translucent egg shell.
    *   **Property**: Floats in a saturated salt solution.

*Mnemonic for Non-bile stained eggs:* **N E H A**
*   **N**ecator americanus
*   **E**nterobius vermicularis
*   **H**ymenolepis nana
*   **A**ncylostoma duodenale

> [!warning] Diagram Alert
> Microscopic appearance of the plano-convex, non-bile stained egg of Enterobius vermicularis

**Transmission and Life Cycle**
*   **Infective Stage**: Embryonated eggs.
*   **Host Requirement**: Humans are the only definitive host. There is no intermediate host.
*   **Modes of Transmission**:
    *   **Feco-oral route**: Ingestion of food, water, or fomites contaminated with eggs.
    *   **Autoinfection**: Intense perianal itching leads to scratching, which contaminates the patient's fingers and nails with eggs. Subsequent hand-to-mouth contact initiates autoinfection.
*   Gravid female worms migrate at night to the perianal region to lay thousands of eggs in the perianal folds, driving the intense irritation.

**Clinical Features**
*   The majority of infections can be asymptomatic.
*   **Pruritus ani**: Intense perianal itching, which is the hallmark symptom and is typically worse at night due to female worm migration.
*   Excoriations and secondary bacterial infections can occur due to intense scratching.
*   **Appendicitis**: Adult worms can migrate into the appendix and cause local inflammation and obstruction.
*   In females, aberrant migration can occasionally lead to [[Vulvovahinitis#Vulvovaginitis|vulvovaginitis]] or [[pelvic inflammatory disease]].

**Laboratory Diagnosis**
Routine [[Viral Gastroenteritis#Stool Examination|stool examination]] is usually unhelpful because the worm lays eggs in the perianal folds, not directly in the feces.
*   **NIH swab (National Institutes of Health swab)**: Uses a specially designed swab to collect eggs from the perianal region.
*   **Cellophane tape method (Scotch tape test)**: Clear adhesive tape is pressed against the perianal skin early in the morning (before bathing or defecation). The tape is then placed on a glass slide and examined microscopically for the characteristic **plano-convex eggs**.
*   **Macroscopic observation**: Adult worms can sometimes be observed directly on the perianal skin or leaving the anus of infected children at night.

**Treatment**
*   **[[Albendazole]]**: 400 mg single dose.
*   **[[Mebendazole]]**: 100 mg single dose.
*   **[[Pyrantel pamoate]]**: 11 mg/kg single dose (maximum 1 g).
*   *Crucial Clinical Step*: The chosen medication must be **repeated after 2 weeks** to kill any newly hatched worms, as these drugs do not kill the eggs themselves.
*   **Family Therapy**: Treatment of all household members is strongly advocated simultaneously to eliminate asymptomatic reservoirs and prevent cyclic reinfection.

**Prevention and Control**
*   Strict hand washing, especially after using the toilet and before meals.
*   Routine and frequent washing of bed clothes, pajamas, and towels in hot water.
*   Maintaining good personal hygiene and keeping fingernails trimmed short.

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
