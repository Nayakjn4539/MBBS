---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 867
---
# Bismuth Subsalicylate

**Overview and Classification**
Bismuth subsalicylate (and related compounds like [[colloidal bismuth subcitrate]]) functions primarily as a mucosal protective agent, an antidiarrheal agent, and an antimicrobial agent. It is widely available as an over-the-counter medication used to treat various gastrointestinal disorders, including [[Epidemiology & control of acute diarrheal disease|diarrhea]], heartburn, and indigestion.

---

### Mechanism of Action
The pharmacological actions of bismuth subsalicylate are multifaceted and can be categorized into three major domains:

1. **Mucosal Protective Effects:**
   * **Ulcer Coating:** It interacts with [[glycoproteins]] in necrotic mucosal tissue to physically coat and protect the ulcer base against stomach acid and [[pepsin]].
   * **Secretion Enhancement:** It stimulates the production of mucin and bicarbonate (HCO3-), fortifying the natural gastric mucosal barrier.
   * **Enzyme Inhibition:** It directly inhibits the proteolytic activity of pepsin.
2. **Antidiarrheal & Antisecretory Effects:**
   * The active moiety decreases prostaglandin (PG) synthesis in the [[intestinal mucosa]].
   * This inhibition subsequently reduces chloride (Cl-) secretion into the bowel lumen, thereby decreasing stool liquidity and volume.
3. **Antimicrobial Effects:**
   * Exerts direct bactericidal effects against enteropathogens that cause acute gastroenteritis.
   * Specifically causes detachment and direct inhibition of ***[[Helicobacter pylori]]***, making it a cornerstone in ulcer eradication therapies.

> [!warning] Diagram Alert
> Flowchart illustrating the tripartite mechanism of Bismuth Subsalicylate: Mucosal coating/PG stimulation, Cl- secretion inhibition, and direct antimicrobial action against H. pylori.

---

### Pharmacokinetics

| Parameter | Description |
| :--- | :--- |
| **Absorption** | **Bismuth:** ~99% passes unabsorbed and unaltered directly into the feces.<br>**Salicylate:** Rapidly and nearly completely absorbed in the stomach and small intestine. |
| **Distribution** | Systemically absorbed salicylate is widely distributed; bismuth remains primarily in the gastrointestinal lumen. |
| **Excretion** | Unabsorbed bismuth is excreted in feces. The absorbed salicylate is primarily excreted by the kidneys via the urine. |

---

### Therapeutic Uses

* **[[Peptic Ulcer Disease]] (PUD):** Used as a key component in **quadruple therapy** for the eradication of ***Helicobacter pylori*** (along with a proton pump inhibitor, tetracycline, and [[metronidazole]]).
* **Traveler's Diarrhea:** Used for both prophylaxis and symptomatic treatment of mild to moderate cases.
* **Episodic Diarrhea & Acute Gastroenteritis:** Reduces stool frequency and improves consistency.
* **Dyspepsia:** Provides symptomatic relief for heartburn, indigestion, nausea, and abdominal cramps.

---

### Dosage & Administration
* **For Diarrhea / Indigestion (OTC Use):** Standard preparations contain ~262 mg each of bismuth and salicylate per dose (e.g., 2 tablets or 30 mL of regular-strength liquid). The dose can be repeated every 30 to 60 minutes as needed, up to a maximum of 8 times a day.
* **For *H. pylori* Eradication:** Dosed conventionally around 120 mg (as Bi2O3) taken 1 hour before the three major meals and at bedtime (typically for 4-8 weeks, or 10-14 days in combination regimens).

---

### Adverse Effects & Toxicity

Although generally safe, bismuth subsalicylate possesses unique and highly testable side effects:

* **Gastrointestinal Discoloration (Harmless but alarming):**
  * Causes black stools (often clinically mistaken for melena/gastrointestinal bleeding).
  * Causes a temporary black tongue and darkening of dentures. 
  * *Pathophysiology:* This occurs because bismuth reacts with bacterial sulfides in the GI tract to form **bismuth sulfide**.
* **Salicylate Toxicity (Salicylism):**
  * Because the salicylate component is systemically absorbed, excessive dosing can lead to toxicity.
  * *Symptoms:* [[Tinnitus]] (ringing in the ears), [[hearing loss]], and various CNS side effects (vertigo, confusion).
* **[[Influenza|Reye's Syndrome]] Risk:**
  * Contraindicated in children and teenagers recovering from a viral infection (e.g., influenza, varicella) due to the risk of triggering Reye's syndrome (fulminant hepatitis and encephalopathy) linked to the salicylate component.

---

### Mnemonic for Bismuth Subsalicylate

Remember **BISMUTH** to recall high-yield exam points:

* **B**lack tongue and stools (forms bismuth sulfide)
* **I**ntestinal secretion decreased (â†“ [[prostaglandins]] and chloride (Cl-) secretion)
* **S**alicylate toxicity (tinnitus, hearing loss)
* **M**ucosal protective (coats ulcers, â†‘ mucin)
* **U**lcers (part of quadruple therapy for *Helicobacter pylori*)
* **T**raveler's diarrhea (prophylaxis and treatment)
* **H**ears ringing (Reminder for tinnitus) / **H**elicobacter pylori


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
