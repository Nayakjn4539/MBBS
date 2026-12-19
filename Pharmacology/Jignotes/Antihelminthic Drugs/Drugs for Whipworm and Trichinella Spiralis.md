---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1221
---
# Drugs for Whipworm and Trichinella Spiralis

### Antihelminthic Drugs for Whipworm and Trichinella spiralis

Whipworm (*Trichuris trichiura*) and [[Trichinella spiralis]] are both medically significant nematodes (roundworms). While whipworm primarily causes intestinal helminthiasis, *Trichinella spiralis* infection ([[trichinosis]]) involves both an intestinal phase and a tissue phase where larvae migrate to skeletal muscle. The primary pharmacological agents used to treat these infections belong to the benzimidazoles class.

---

#### 1. Mebendazole
[[Mebendazole]] is a synthetic benzimidazole derivative and is considered a first-line agent for the treatment of both whipworm and intestinal stages of *Trichinella spiralis*. 

**Mechanism of Action:**
*   Binds selectively to parasite beta-tubulin.
*   Inhibits microtubule polymerization in the parasite, causing disruption of cellular structure.
*   Blocks [[glucose transport]] into the parasite, depleting energy stores and leading to immobilization and slow death. Affected parasites are subsequently expelled in the feces.

> [!warning] Diagram Alert
> Mechanism of action of benzimidazoles showing inhibition of beta-tubulin polymerization and subsequent blockade of glucose transport in nematodes

**Pharmacokinetics:**
*   **Absorption:** Poor oral bioavailability (approx. 22%) due to extensive first-pass metabolism in the liver. 
*   **Distribution:** Acts primarily as a luminal amebicide/anthelmintic because most of the drug remains in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Excretion:** Excreted primarily in feces.

**Clinical Application & Dosing:**
*   **Whipworm (*Trichuris trichiura*):** Dose is 100 mg twice daily for 3 days. It is noted to be highly effective and often more effective than [[albendazole]] for adult whipworm eradication.
*   **Trichinosis (*Trichinella spiralis*):** Dose is typically 200 mg twice daily for 4 days. While it effectively expels adult worms from the intestine, its efficacy in killing tissue-migrated larvae in the muscle is uncertain due to its poor systemic absorption.

**Adverse Effects & Contraindications:**
*   **Adverse Effects:** Generally well tolerated. Mild [[Chronic abdominal pain|abdominal pain]], nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease\|diarrhea]]. 
*   **Contraindications:** Contraindicated during pregnancy, although it is sometimes utilized in mass treatment programs during the second or third trimester when benefits outweigh risks.

---

#### 2. Albendazole
Albendazole is a broad-spectrum benzimidazole congener that serves as an excellent alternative or superior agent depending on the stage and location of the helminthic infection.

**Mechanism of Action:**
*   Shares the same mechanism as mebendazole (inhibits microtubule polymerization by binding to beta-tubulin).

**Pharmacokinetics:**
*   **Absorption:** Erratic oral absorption. 
    *   Taking the drug on an **empty stomach** is preferred for targeting intestinal worms (like whipworm).
    *   Taking the drug with **fatty food** significantly enhances systemic absorption for treating tissue-residing parasites (like *Trichinella* larvae).
*   **Metabolism:** Rapidly undergoes hepatic metabolism to an active metabolite, albendazole sulfoxide, which distributes widely into various tissues.
*   **Excretion:** Excreted via the urine.

**Clinical Application & Dosing:**
*   **Whipworm:** A single 400 mg oral dose is often adequate for treating soil-transmitted helminths including whipworm, particularly in mass treatment programs. Some sources suggest it is superior to mebendazole in curing pediatric trichuriasis.
*   **Trichinosis:** Highly effective against tissue-residing worms because its active metabolite, albendazole sulfoxide, readily penetrates tissues to target migrating or encysted *Trichinella* larvae.

**Adverse Effects & Contraindications:**
*   **Adverse Effects:** Fewer gastrointestinal side effects than mebendazole. May cause mild epigastric pain, dizziness, and headache. Long-term use (for tissue cysts) requires monitoring for [[Alcohol Toxicity|hepatotoxicity]] and [[agranulocytosis]].
*   **Contraindications:** Contraindicated in pregnancy and in children under 2 years of age.

---

#### 3. Other Agents
*   **Oxantel pamoate:** Used as an alternative or in combination therapy specifically targeting whipworm infestations.

---

### Summary Comparison Table

| Feature | Mebendazole | Albendazole |
| :--- | :--- | :--- |
| **Drug Class** | Benzimidazoles | Benzimidazoles |
| **Active Metabolite** | None (metabolites are inactive) | Albendazole sulfoxide |
| **Systemic Penetration** | Poor (acts mostly in the gastrointestinal tract) | Good (especially when taken with fatty food) |
| **Whipworm Dosing** | 100 mg twice daily for 3 days | 400 mg single dose |
| **Trichinella Efficacy** | Clears intestinal adults; poor against muscle larvae | Superior efficacy against tissue-residing larvae |
| **Food Interaction** | Not significantly affected | Fatty food increases absorption for tissue targeting |

---
**Mnemonic for Benzimidazoles:**
**"BEND your TUBES"**
*   **BEND**imidazoles (mebendazole, albendazole)
*   Inhibit **TUB**ulin polymerization (Î²-tubulin) preventing microtubule formation in worms.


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
