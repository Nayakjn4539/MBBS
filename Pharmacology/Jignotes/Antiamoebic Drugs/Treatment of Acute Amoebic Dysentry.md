---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1204
---

# Treatment of Acute Amoebic Dysentry

### Treatment of Acute Amoebic Dysentery 

Acute amoebic dysentery (also known as [[intestinal amoebiasis]]) is an infection of the intestinal tract primarily caused by the protozoan [[Entamoeba histolytica]]. The condition ranges from asymptomatic carriage to severe dysentery and invasive extraintestinal disease (such as [[amoebic liver abscess]]). 

Optimal management requires sequential or combination therapy depending on the clinical severity, with the primary goal being the elimination of invasive trophozoites from tissues and the eradication of infectious cysts from the bowel lumen.

---

#### Classification of Antiamoebic Drugs
Therapeutic agents for [[amoebiasis]] are classified according to their primary site of action:

1. **Mixed Amebicides / Tissue Amebicides**: Effective against both the luminal and systemic forms of the disease. 
2. **Luminal Amebicides**: Act directly on the parasite within the lumen of the bowel. These are primarily used to eradicate cysts and prevent carrier states. 
3. **Systemic Amebicides**: Effective against amoebas in the intestinal wall and liver.

> [!warning] Diagram Alert
> flowchart showing the life cycle of entamoeba histolytica and the specific anatomical sites of action for luminal, systemic, and mixed amebicides

---

#### Standard Treatment Regimens for Amoebiasis

All patients with invasive disease require treatment first with a systemically active compound (to clear invading trophozoites) and subsequently with a luminal amebicide (to eliminate any surviving organisms in the colon).

| Clinical Presentation | Drug Regimen | Dosage & Duration |
| :--- | :--- | :--- |
| **Asymptomatic Carriers** | **Luminal Amebicide Only:** <br>[[Antiamoebic Drugs\|Diloxanide furoate]] OR [[Paromomycin]] OR Iodoquinol | Tab. Diloxanide furoate 500 mg t.d.s. (three times a day) for 10 days. |
| **Mild to Moderate Intestinal Amoebiasis (Dysentery)** | **Mixed Amebicide + Luminal Amebicide:** <br>[[Metronidazole]] (or [[Tinidazole]]) followed by Diloxanide furoate | Tab. Metronidazole 400 mg t.d.s. + Tab. Diloxanide furoate 500 mg t.d.s. for 7–10 days. |
| **Severe Amoebic Dysentery & Extraintestinal Amoebiasis** | **Parenteral Mixed Amebicide + Luminal Amebicide:** <br>Intravenous (IV) Metronidazole followed by luminal agent | IV Metronidazole (for patients too ill to take oral drugs); 800 mg t.d.s. for 7 to 10 days, followed by luminal eradication. |

---

#### Key Pharmacological Profiles of Antiamoebic Agents

##### 1. Nitroimidazoles (Metronidazole, Tinidazole, [[Secnidazole]], [[Ornidazole]])
These are the cornerstones of therapy for symptomatic and invasive amoebiasis.
* **Mechanism of Action:** These drugs undergo intra-parasitic reduction, forming highly reactive intermediate metabolites that damage parasitic DNA and proteins.
* **Pharmacokinetics:** Highly bioavailable (≥80% orally). They distribute well throughout body tissues and fluids, making them excellent for extraintestinal infections like amoebic liver abscess.
* **Adverse Effects:** 
  * Headache
  * Metallic taste
  * Gastrointestinal upset (nausea, anorexia)
  * **Disulfiram-like effect**: Patients must strictly avoid alcohol to prevent severe flushing, nausea, and [[tachycardia]].

##### 2. Luminal Agents
* **Paromomycin:** An aminoglycoside antibiotic that acts as a luminal agent to eradicate *E. histolytica* from the gut. It is often the drug of choice for the luminal phase due to the severe side effects associated with older 8-hydroxyquinolones.
* **Diloxanide Furoate:** Highly effective luminal agent, exceptionally well tolerated. 
* **Iodoquinol:** An alternative luminal agent, though less preferred due to potential toxicity.

##### 3. [[Nitazoxanide]]
* **Overview:** A broad-spectrum salicylamide congener.
* **Mechanism:** It is a prodrug that converts to the active form, tizoxanide, which inhibits the pyruvate-ferredoxin oxidoreductase (PFOR) enzyme—an essential electron transport pathway in anaerobic organisms. 
* **Clinical Utility:** Useful against *E. histolytica*, as well as other protozoa like *Giardia* and *[[Cryptosporidium]]*.

---

#### Easy to Remember Mnemonics

**Mnemonic for Classification of Antiamoebic Drugs:**
To remember the primary luminal agents, think: **"DIP into the lumen!"**
* **D** - Diloxanide furoate
* **I** - Iodoquinol
* **P** - Paromomycin

To remember the systemic/mixed agents, think: **"Make Trophozoites Stop (MTS)!"**
* **M** - Metronidazole
* **T** - Tinidazole
* **S** - Secnidazole

**Mnemonic for Metronidazole Side Effects:** 
Think **"M-E-T-R-O"**:
* **M** - Metallic taste
* **E** - Ethanol intolerance (Disulfiram-like reaction)
* **T** - Tummy upset (Nausea/anorexia)
* **R** - Reddish-brown urine
* **O** - Ouch! (Headache / Neuropathy)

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
