---
status: pending
tags: []
subject: Dermatology
topic: Parasitic Infections
up: 94
---
# Trypanosomiasis-African Sleeping Sickness

### [[Trypanosomiasis]] - African Sleeping Sickness

#### Etiology and Epidemiology
[[African trypanosomiasis]], commonly known as African sleeping sickness, is a systemic parasitic infection caused by protozoa of the family Trypanosomidae. It is transmitted to humans through the bite of the tsetse fly. There are two distinct forms of the disease based on the geographic location and the specific subspecies of the parasite:

*   **West African trypanosomiasis (Gambian form)**
    *   **Pathogen:** *Trypanosoma brucei gambiense*
    *   **Vector:** *Palpalis* group of tsetse flies (found close to water).
    *   **Host:** Humans are the only vertebrate host.
    *   **Demographics:** Highest incidence in men aged 20–40 in tropical areas of West and Central Africa. 
    *   **Course:** Chronic illness lasting several years with progressive [[AIDS#Central Nervous System Involvement|central nervous system involvement]].
*   **East African trypanosomiasis (Rhodesian form)**
    *   **Pathogen:** *Trypanosoma brucei rhodesiense*
    *   **Vector:** *Glossina morsitans* (a species of tsetse fly found in savannah habitats).
    *   **Host:** Humans, wild game, and livestock (reservoir hosts).
    *   **Demographics:** Endemic among cattle-raising tribes of East Africa.
    *   **Course:** Acute, stormy, and fatal course lasting weeks to months.

*(Note: American trypanosomiasis, or [[Chagas disease]], is caused by a different parasite, *[[Trypanosoma cruzi]]*, and is transmitted by the reduviid bug).*

> [!warning] Diagram Alert
> Map of Africa detailing the geographic distribution of T. b. gambiense (West/Central) versus T. b. rhodesiense (East), along with the life cycle of the parasite in the tsetse fly and human host

---

#### Clinical Features
The clinical manifestations of African sleeping sickness present in stages, starting with cutaneous signs and progressing to systemic and neurologic involvement. 

**Early Cutaneous Manifestations:**
*   **Trypanosome chancre**: An ulcerated, erythematous nodule that develops at the site of the tsetse fly bite.
*   **Evanescent erythema** and **[[erythema multiforme]]**.
*   **[[Angioedema]]**: Circumscribed swellings and edema.
*   **Erythema nodosum-like lesions**: Deep, annular erythematous lesions (more frequently seen in the Rhodesian form).

**Systemic and Late Manifestations:**
*   **Constitutional Symptoms:** [[Fever]], malaise, headache, and joint pains.
*   **Lymphadenopathy**: Generalized lymph node enlargement is common. 
    *   **Winterbottom's sign**: A pronounced and characteristic unilateral enlargement of the posterior cervical lymph nodes.
*   **Neurologic Stage:** If left untreated, the parasite crosses the Blood-Brain Barrier, leading to progressive central nervous system disease (lethargy, sleep disturbances, ascending paralysis, and ultimately death).

---

#### Differential Diagnosis
When evaluating early cutaneous lesions and systemic symptoms, consider the following:
*   [[Cellulitis]]
*   Erythema multiforme from other infectious/drug causes
*   Chagas disease (if geographic exposure matches the Americas; characterized by Romaña's sign)

---

#### Treatment and Management
Pharmacologic therapy depends heavily on the causative subspecies and whether the [[central nervous system]] (CNS) has been invaded by the parasite.

| Disease Variant | Disease Stage | Drug of Choice | Alternatives / Notes |
| :--- | :--- | :--- | :--- |
| **West African trypanosomiasis** (*T. b. gambiense*) | First Stage (Hemolymphatic / No CNS involvement) | Pentamidine isethionate | Standard first-line therapy. |
| **West African trypanosomiasis** (*T. b. gambiense*) | Second Stage (CNS involvement) | Melarsoprol | Eflornithine is a highly effective alternative to Melarsoprol for second-stage disease. |
| **East African trypanosomiasis** (*T. b. rhodesiense*) | First Stage (Hemolymphatic / No CNS involvement) | Suramin | A complex, non-metal-containing organic compound. |
| **East African trypanosomiasis** (*T. b. rhodesiense*) | Second Stage (CNS involvement) | Melarsoprol | Capable of crossing the blood-brain barrier to treat severe neurologic disease. |

> **Mnemonic for African Sleeping Sickness Treatment:**
> **"S.M.P.E. - Sleeping Men Provide Energy"**
> *   **S**uramin = **S**tart of East African (1st stage)
> *   **M**elarsoprol = **M**ind of East/West (2nd stage CNS)
> *   **P**entamidine = **P**reliminary West African (1st stage)
> *   **E**flornithine = **E**nd-stage West African (2nd stage alternative)

> **Mnemonic for Disease Pace:**
> *   **East** is **Fast** (*T. b. rhodesiense* is acute and rapidly fatal).
> *   **West** is **Rest** (*T. b. gambiense* is chronic and slowly progressive).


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
