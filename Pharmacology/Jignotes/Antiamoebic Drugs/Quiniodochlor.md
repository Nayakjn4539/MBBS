---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1201
---

# Quiniodochlor

### Quiniodochlor (Iodochlorohydroxyquinoline)

Quiniodochlor, also known as quinodochlor or iodochlorohydroxyquinoline, is an antiamoebic medication belonging to the class of 8-hydroxyquinolines. It was widely employed in the past as a luminal amebicide but has largely been superseded by newer agents due to its side effect profile and inferior efficacy compared to [[Dilozanide furoate#Diloxanide Furoate|diloxanide furoate]].

#### Spectrum of Activity
*   **Amoebae:** Highly effective against [[Entamoeba histolytica]]. It eradicates both luminal trophozoites and cyst forms residing in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Protozoa:** Effective against the flagellated protozoan causing [[giardiasis]].
*   **Other Microbes:** Possesses local antimicrobial properties and is used for the topical treatment of fungal infections, bacterial infections, and [[Trichomonas vaginalis]] infections.

#### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Exhibits variable absorption from the intestine. The unabsorbed portion of the drug reaches the lower bowel where it exerts its local action on luminal amoebae and cysts. |
| **Metabolism** | The absorbed fraction is metabolized in the liver. |
| **Excretion** | Eliminated from the body via the kidneys. |
| **Half-life** | Has a relatively long half-life of approximately 12 hours. |

> [!warning] Diagram Alert
> Flowchart illustrating the pharmacokinetic pathway of Quiniodochlor: Oral administration -> Variable intestinal absorption -> Unabsorbed drug acts on lower bowel cysts/trophozoites -> Absorbed drug undergoes hepatic metabolism -> Renal excretion.

#### Clinical Uses and Dosage
Although its systemic use has declined, quiniodochlor has applications in the following conditions:

1.  **[[Intestinal Amoebiasis]] & Giardiasis:** 
    *   *Dose:* 250 to 500 mg administered orally three times a day for 2 weeks.
2.  **Trichomonas vaginitis:** 
    *   *Dose:* 200 mg administered intravaginally for 2 weeks. 
3.  **Local Infections:** Used topically for localized superficial fungal infections and bacterial infections.

#### Adverse Effects
The clinical utility of quiniodochlor is severely limited by its dose-dependent and cumulative toxicities. 

*   **Gastrointestinal:** Diarrhea and characteristic passage of green stools.
*   **Dermatological:** Skin rashes and pruritis.
*   **Neurological Toxicity:** Dose-related [[Inherited Peripheral Neuropathy|peripheral neuropathy]] and rare but severe [[optic neuritis]]. 
*   **Iodism:** Chronic administration leads to toxic accumulation of iodine, resulting in a syndrome called iodism. Features include:
    *   Ptyalism (excessive salivation)
    *   Coryza (inflammation of the nasal mucosa)
    *   Frontal headache
    *   Emaciation and skin eruptions
    *   [[Goiter]].
*   **Acute [[Hypersensitivity]]:** Patients with underlying iodine sensitivity may develop an acute allergic reaction characterized by chills, [[hyperthermia]], [[angioedema]], and cutaneous hemorrhages.

#### Contraindications & Precautions
*   **Long-term Therapy:** Strictly avoided to prevent the development of iodism and progressive neurological damage.
*   **Iodine Allergy:** Absolutely contraindicated in patients with known sensitivity to iodine-containing compounds.

#### Mnemonic for Quiniodochlor Adverse Effects
Remember the acronym **"I DO GREEN"** to recall the major toxicities:
*   **I** - **Iodism** (Goiter, ptyalism, coryza) & **Iodine sensitivity** (angioedema, hyperthermia)
*   **D** - **Diarrhea**
*   **O** - **Optic neuritis**
*   **G** - **Green stools**
*   **R** - **Rashes**
*   **E** - **Emaciation** (due to chronic toxicity)
*   **E** - **Extremity neuropathy** (peripheral neuropathy)
*   **N** - **Nasal inflammation** (Coryza)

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
