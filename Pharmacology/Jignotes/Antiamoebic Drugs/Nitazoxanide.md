---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1200
---

# Nitazoxanide

### Nitazoxanide Overview
Nitazoxanide is a synthetic salicylamide derivative (specifically, N-[nitrothiazolyl] salicylamide) that is structurally related to the anthelmintic drug [[niclosamide]]. It functions as an oral, broad-spectrum antiparasitic agent with notable antiprotozoal, anthelmintic, antibacterial, and even antiviral properties. 

### Mechanism of Action
* **Prodrug Conversion:** Nitazoxanide is administered as a prodrug. Upon absorption in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], it is rapidly converted to its active circulating metabolite, **tizoxanide** (desacetyl-nitazoxanide).
* **Enzyme Inhibition:** Tizoxanide exerts its antimicrobial effect by inhibiting the **pyruvate:ferredoxin oxidoreductase (PFOR)** enzyme-dependent electron transfer reaction.
* **Energy Depletion:** The PFOR pathway is an essential component of anaerobic energy metabolism. By blocking this pathway, tizoxanide halts the growth and survival of targeted organisms, such as the trophozoites and cysts of protozoa.

> [!warning] Diagram Alert
> mechanism of action of nitazoxanide showing oral absorption, conversion to the active metabolite tizoxanide, and the subsequent blockade of the PFOR enzyme pathway in anaerobic parasites

### Antimicrobial Spectrum
Nitazoxanide acts as a highly versatile agent against mixed infections, targeting multiple classes of pathogens.

| Pathogen Category | Susceptible Organisms |
| :--- | :--- |
| **Protozoa** | Cryptosporidium parvum, Giardia intestinalis (including metronidazole-resistant giardiasis), [[Entamoeba histolytica]], [[Trichomonas vaginalis]]. |
| **Helminths (Worms)** | [[Ascaris lumbricoides]] (roundworm), [[Hymenolepis nana]] (dwarf tapeworm), [[Strongyloides stercoralis]] (threadworm), [[Enterobius vermicularis]] (pinworm), and [[Fasciola hepatica]] (liver fluke). *Note: Recent clinical trials have led to some reconsideration of its utility for hookworm and whipworm infections*. |
| **Bacteria** | Certain microaerophilic bacteria and anaerobes, notably [[Clostridium difficile]] and [[Helicobacter pylori]]. |
| **Viruses** | Exhibits broad-spectrum antiviral activity, notably identified as a potential treatment for [[influenza]] and gastrointestinal viral infections. |

### Pharmacokinetics (ADME)
* **Absorption:** It is administered orally and absorbed through the small intestine.
* **Metabolism:** Undergoes rapid conversion to tizoxanide, which is subsequently glucuronide conjugated. 
* **Excretion:** The metabolites are eliminated from the body via both the urine and the [[bile]].

### Clinical Indications & Dosage
* **FDA-Approved Uses:** Nitazoxanide is the FDA-approved drug of choice for the treatment of cryptosporidiosis and [[giardiasis]] in adults and immunocompetent children.
* **Mixed Infections:** Used effectively as a single agent to treat mixed intestinal parasitic infections containing both protozoa and helminths.
* **Bacterial Eradication:** Can be utilized alongside other medications in Helicobacter pylori eradication regimens.
* **Standard Dosage:** For typical protozoal infections, the dosage is **500 mg twice daily** for 3 to 7 days, depending upon the specific type of infection.

### Adverse Effects
Nitazoxanide is generally very well tolerated, and significant side effects are rare. When adverse reactions do occur, they are typically mild and localized to the gastrointestinal tract or [[central nervous system]]:
* **Gastrointestinal:** Abdominal pain, nausea, and [[constipation]].
* **Neurological:** Headache and dizziness.

### Mnemonic for Nitazoxanide
Remember the acronym **NITA** to recall its core pharmacological profile:
* **N** - **N**itrothiazolyl salicylamide (It is a prodrug related to niclosamide)
* **I** - **I**nhibits the **PFOR** enzyme
* **T** - **T**izoxanide is the active metabolite
* **A** - **A**ctive against Amoeba, Giardia, Cryptosporidium, and Helminths!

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
