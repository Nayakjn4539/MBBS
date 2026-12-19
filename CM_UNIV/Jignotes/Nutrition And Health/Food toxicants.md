---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 394
---

# Food toxicants

### Food Toxicants in Public Health

Food toxicants are chemical substances present in food, either naturally or due to fungal contamination and adulteration, which cause adverse health effects upon ingestion. They pose a major public health hazard and can lead to acute or chronic outbreaks in a community.

#### Summary of Major Food Toxicants

| Disease | Causative Toxin | Food Source / Adulterant | Organ/System Affected |
| :--- | :--- | :--- | :--- |
| **Neurolathyrism** | Beta-oxalyl-amino-alanine (BOAA) | *Lathyrus sativus* (Khesari Dal) | Nervous System |
| **Epidemic Dropsy** | Sanguinarine | *Argemone mexicana* in Mustard oil | Cardiovascular & Eye |
| **Endemic Ascites** | Pyrrolizidine alkaloids | *Crotalaria* (Jhunjhunia) in Millets | Liver |
| **Aflatoxicosis** | Aflatoxin (B1, G1) | *Aspergillus* spp. on stored grains | Liver |
| **Ergotism** | Ergot alkaloids | *Claviceps fusiformis* on Bajra/Rye | Vascular & GIT |

---

### 1. Neurolathyrism

A crippling disease of the nervous system prevalent in regions where people consume large quantities of *Lathyrus sativus* (Khesari Dal) over a prolonged period (usually 2-6 months).

*   **Toxin:** Beta-oxalyl-amino-alanine (**BOAA**).
*   **Host Factor:** Mostly affects young men between 15 to 45 years.
*   **Clinical Presentation:** Develops gradually and presents as spastic paralysis of the lower limbs.
    *   *Stages:* Latent stage ➔ No-stick stage ➔ One-stick stage ➔ Two-stick stage ➔ Crawler stage.
*   **Prevention & Control:**
    1.  **Steeping method:** Soaking the pulse in hot water for 2 hours, draining the water, and sun-drying (toxin is water-soluble).
    2.  **Parboiling:** Soaking in lime water overnight followed by boiling.
    3.  **Vitamin C prophylaxis:** 500-1000 mg of ascorbic acid daily for a week can repair early damage.
    4.  **Banning the crop** and using genetically low-toxin strains.

> [!warning] Diagram Alert
> Flowchart showing the progressive clinical stages of Neurolathyrism from Latent stage down to the Crawler stage

---

### 2. Epidemic Dropsy

Occurs due to the consumption of mustard oil adulterated (accidentally or deliberately) with the seeds of *Argemone mexicana* (prickly poppy). 

*   **Toxin:** **Sanguinarine**.
*   **Pathogenesis:** The toxin interferes with the oxidation of *pyruvic acid*, causing its accumulation in the blood.
*   **Clinical Picture:** Sudden, bilateral, *non-inflammatory* pedal edema. Other features include diarrhea, dyspnea, congestive cardiac failure, and even glaucoma. It can also manifest as *sarcoids* (dilatation of skin capillaries).
*   **Diagnosis/Testing:**
    *   **Nitric acid test:** Addition of nitric acid gives a brown to orange-red color.
    *   **Paper chromatography test:** *Most sensitive test*, detecting up to 0.0001% of the oil.

---

### 3. Aflatoxicosis

Aflatoxicosis is caused by ingestion of fungal mycotoxins produced under conditions of improper storage.

*   **Toxin:** **Aflatoxins B1 and G1** (potent hepatotoxins and carcinogens).
*   **Agent:** *Aspergillus flavus* and *Aspergillus parasiticus*.
*   **Source:** Heavily infests groundnuts, maize, parboiled rice, and wheat when stored under high moisture (>16%) and warm temperatures (11–37°C).
*   **Clinical Picture:** Hepatitis, liver cirrhosis, enteritis, and hepatocellular carcinoma.
*   **Prevention:** Ensure proper sun-drying of grains. Moisture content during storage must be kept strictly **below 10%**.

---

### 4. Ergotism

A toxic condition caused by consumption of grains infested with a *field fungus* during the flowering stage.

*   **Toxin:** Ergot alkaloids.
*   **Agent:** *Claviceps fusiformis* or *Claviceps purpurea*.
*   **Source:** Bajra (most susceptible), rye, sorghum, and wheat.
*   **Clinical Picture:**
    *   *Acute:* Nausea, repeated vomiting, giddiness, and drowsiness.
    *   *Chronic:* Painful cramps in limbs and *peripheral gangrene* due to severe capillary vasoconstriction.
*   **Prevention:** 
    *   Safe limit: **0.05 mg / 100 grams** of food material.
    *   Infested grains can be easily removed by **floating them in 20% salt water**, hand-picking, or air floatation.

---

### 5. Endemic Ascites

An outbreak first reported in Sarguja district (Madhya Pradesh) among tribal populations. 

*   **Toxin:** **Pyrrolizidine alkaloids** (Hepatotoxic).
*   **Adulterant:** *Crotalaria* (Jhunjhunia) weed seeds contaminating the staple millet *Panicum miliare* (Gondhli).
*   **Clinical Picture:** Rapidly developing ascites, jaundice, and a very high mortality rate (up to 40%).
*   **Prevention:** Simple sieving of the millet at the household level to remove the smaller weed seeds and extensive deweeding of fields.

> [!warning] Diagram Alert
> Side-by-side visual comparison differentiating safe Mustard seeds from toxic Argemone mexicana seeds

---

### 💡 Mnemonics to Remember Food Toxicants 

*   **S**am **A**te **M**ustard **D**rops:
    *   **S**anguinarine ➔ **A**rgemone ➔ **M**ustard oil ➔ **D**ropsy
*   **B**oys **L**ike **K**icking: 
    *   **B**OAA ➔ **L**athyrism ➔ **K**hesari Dal (Causes leg paralysis)
*   **P**irates **A**scend **C**rocodile **M**ountains: 
    *   **P**yrrolizidine ➔ **A**scites ➔ **C**rotalaria ➔ **M**illet

---

### 🩺 Clinical Relevance
Recognizing these specific clinical syndromes (like sudden non-inflammatory pedal edema in a family, or spastic paralysis in young males from a specific demographic) is crucial for doctors and public health workers to immediately identify the source of food adulteration and stop localized outbreaks from turning into widespread epidemics. Prompt reporting to food safety authorities (*FSSAI/PFA enforcement*) saves lives.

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
