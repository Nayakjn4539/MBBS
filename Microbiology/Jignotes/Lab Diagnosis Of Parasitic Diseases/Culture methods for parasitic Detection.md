---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Parasitic Diseases
up: 269
---

# Culture methods for parasitic Detection

### Overview of Culture Methods in Diagnostic Parasitology

In routine clinical practice, culture media are not extensively used for diagnostic parasitology. However, they play an indispensable role in research, teaching, drug susceptibility testing, and the preparation of parasitic antigens for [[Syphilis#Serological Tests|serological tests]]. When employed, culture techniques vary significantly depending on the nature of the target organism, ranging from simple agar formulations to complex cell lines.

### Culture of Intestinal Protozoa

#### 1. Entamoeba histolytica
Cultivation of *[[Entamoeba histolytica]]* is broadly divided into two major categories:
*   **Polyxenic culture**: This medium contains a bacterial supplement, starch, and serum which provide nourishment to the amoeba. It is primarily used for the isolation of the organism from the stool of suspected patients.
*   **Axenic culture**: This medium is entirely free from bacterial flora. Because there is no bacterial interference, it is extensively used for studying pathogenicity, performing drug susceptibility testing, and preparing pure amoebic antigen for immunological assays.

**Common Media Used for E. histolytica:**
*   Boeck and Drbohlav’s medium
*   Balamuth’s medium
*   Nelson’s medium
*   Robinson’s medium

> **Mnemonic:** To remember E. histolytica culture media, remember **"BRB, Need Amoeba"** 
> **B**oeck & Drbohlav's, **R**obinson's, **B**alamuth's, **N**elson's.

#### 2. Giardia lamblia and Trichomonas vaginalis
*   **Diamond's (TYM) medium** and **Hollander’s modification** of TYM medium are the preferred media for cultivating these intestinal and urogenital flagellates.
*   Cell lines, such as the **McCoy cell line**, are highly sensitive and capable of detecting as few as three trophozoites/mL.

### Culture of Hemoflagellates

Hemoflagellates such as *[[Leishmaniasis|Leishmania]]* species and *[[Trypanosoma Brucei|Trypanosoma]]* species require specialized nutrient-rich environments.
*   **NNN medium (Novy, McNeal and Nicolle)**: A classic biphasic medium consisting of two parts salt agar and one part defibrinated fresh rabbit blood. The medium is dispensed and allowed to solidify in a slanted position. It is highly effective in supporting the transformation of amastigote forms to promastigote forms, which then multiply by binary fission.
*   **Schneider’s liquid medium** (or Schneider’s drosophila medium): Found to be more sensitive and rapid than NNN media for the cultivation of *Leishmania*.
*   **Yaeger’s LIT medium**: Specifically utilized for the cultivation of the agent of [[Chagas Disease|Chagas' disease]] (*[[Trypanosoma cruzi]]*).
*   **USAMRU blood agar medium**: Also employed for *Leishmania*.

### Culture of Malaria Parasites

Cultivation techniques for *Plasmodium species* are predominantly utilized for the preparation of malaria antigens rather than routine diagnosis.
*   **Trager and Jensen technique**: This is the most widely utilized continuous culture method for *Plasmodium*. It utilizes **RPMI 1640 medium** supplemented with human serum and erythrocytes under a specialized gaseous environment.

> [!warning] Diagram Alert
> Flowchart of Trager and Jensen technique for continuous cultivation of Plasmodium species in RPMI 1640 medium

### Culture of Free-Living Amoebae

Free-living amoebae that cause central nervous system infections require specific conditions, often leveraging their natural predatory behavior towards bacteria.
*   **[[Naegleria fowleri]] and Acanthamoeba species**: These are routinely cultured on **nonnutrient agar (NNA)** plates that have been pre-coated with Gram-negative bacilli, such as *[[Escherichia coli]]* or *Enterobacter aerogenes*. The amoebae feed on the bacteria, creating visible "tracks" or clearing zones on the agar.
*   **[[Balamuthia mandrillaris]]**: Unlike other free-living amoebae, this organism *does not* grow on agar plates coated with bacteria. It is an obligate pathogen of mammalian cells in vitro and requires tissue culture on cell lines such as **monkey kidney cell line**, **HEp2**, **Vero**, or **diploid macrophage cell line**.

### Culture of Microsporidia

Obligate intracellular parasites like *Microsporidium species* require active host cell metabolism for replication.
*   Cultivation requires specialized cell lines such as **Vero**, **RK13**, and **MRC-5 cell lines**.

### Culture of Helminths (Coproculture)

Coproculture techniques are employed to isolate and concentrate nematode larvae from stool samples, particularly when the initial parasitic load is low or when specific differentiation of larval stages is required.
*   **Harada Mori filter paper method**
*   **Charcoal culture**
*   **Petridish culture technique** (Slant culture)
*   **Agar plate technique**: This method is highly sensitive and recommended for the diagnosis of **[[Strongyloides stercoralis]]** and **hookworm larvae**. Feces are placed on the agar, and as the larvae hatch and crawl over the surface, they carry bacteria with them, leaving visible tracks or furrows. Daily screening of these furrows for up to 6 consecutive days significantly increases diagnostic sensitivity.

### Summary of Parasites and Culture Media

| Parasite | Culture Media / Method |
| :--- | :--- |
| *Entamoeba histolytica* | Boeck and Drbohlav’s medium, Balamuth’s medium, Nelson’s medium, Robinson’s medium |
| *[[Giardia lamblia]]* & *[[Trichomonas vaginalis]]* | Diamond's (TYM) medium, McCoy cell line |
| *[[Leishmania donovani]]* & *Trypanosoma cruzi* | NNN medium, Schneider’s liquid medium, Yaeger’s LIT medium |
| *Plasmodium species* | Trager and Jensen technique (using RPMI 1640 medium) |
| *Naegleria fowleri* & *Acanthamoeba species* | Nonnutrient agar coated with *Escherichia coli* |
| *Balamuthia mandrillaris* | Vero, HEp2, monkey kidney cell line |
| *Strongyloides stercoralis* & *[[Hookworm Infection\|Hookworm]]* | Agar plate technique, Harada Mori filter paper method, Charcoal culture |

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
