---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 262
---

# What are the types of oral contraceptives used

### Types of Oral Contraceptives in Public Health

Oral contraceptives are one of the most effective, temporary, and reversible spacing methods of family planning. They are classified into several types based on their hormonal composition and dosing schedule. 

> [!warning] Diagram Alert
> Flowchart classifying the different types of oral contraceptives including combined pills, minipills, emergency pills, and non-steroidal pills along with their primary mechanisms of action

#### **1. Combined Oral Contraceptive Pills (OCPs)**
This is the major spacing method used worldwide. It contains a combination of synthetic estrogen and progestogen.
*   **Composition:** Most formulations contain a low dose of synthetic estrogen (Ethinyl estradiol 30–35 mcg) and a progestogen (e.g., Levonorgestrel 0.15 mg or Norgestrel).
*   **Administration:** Taken daily for 21 consecutive days starting on the 5th day of the menstrual cycle, followed by a 7-day break during which withdrawal bleeding occurs. Modern packs include 28 pills (21 hormonal pills + 7 iron/ferrous fumarate tablets) to maintain the daily habit and prevent anemia.
*   **Mode of Action:** Prevents the release of the ovum from the ovary by blocking the pituitary secretion of gonadotropins.
*   **Types based on dosing:**
    *   *Monophasic:* Constant dose of estrogen and progestin throughout the 21 days.
    *   *Biphasic & Triphasic:* Varying concentrations of hormones to closely parallel the natural physiological menstrual cycle.

#### **2. Progestogen-Only Pill (POP) / "Minipill" / "Micropill"**
*   **Composition:** Contains only a small dose of progestogen (e.g., Levonorgestrel or Norethisterone) and is completely devoid of estrogen.
*   **Administration:** Taken continuously every day without a break. 
*   **Mode of Action:** Renders the cervical mucus thick and scanty, inhibiting sperm penetration. It also inhibits tubal motility and delays the transport of the ovum.
*   **Target Population:** Highly recommended for older women with cardiovascular risks, young women with neoplasia risk factors, and <u>lactating mothers</u> (preferably started 6 weeks post-partum) since it does not suppress breast milk production.

#### **3. Post-Coital Pill (Emergency Contraception)**
Used to prevent pregnancy following an unprotected sexual intercourse, contraceptive failure (e.g., condom rupture), or sexual assault.
*   **Levonorgestrel (LNG) pill:** The drug of choice. A single dose of 1.5 mg, or two doses of 0.75 mg taken 12 hours apart. Must be administered ideally within 72 hours (or up to 5 days) of unprotected intercourse.
*   **Yuzpe Regimen:** Uses combined OCPs in large doses. Typically, 4 pills of low-dose OCPs immediately, followed by 4 pills 12 hours later.
*   **Mifepristone (RU-486):** A 10 mg or 600 mg dose given within 72 hours.

#### **4. Centchroman (Saheli / Chhaya)**
*   **Composition:** It is a synthetic, **non-steroidal**, and non-hormonal oral contraceptive. 
*   **Active Chemical:** Ormeloxifene.
*   **Mode of Action:** Acts as a Selective Estrogen Receptor Modulator (*SERM*). It causes embryo-uterine asynchrony, accelerates blastocyst formation, and inhibits nidation (implantation) in the uterus.
*   **Administration:** It is a "once-a-week" pill. Initially taken twice a week for the first 3 months, and then once a week for as long as contraception is desired.

#### **5. Once-a-Month Pill**
*   **Composition:** Contains a long-acting estrogen (Quinestrol) combined with a short-acting progestogen.
*   **Drawbacks:** Currently considered disappointing due to a high failure/pregnancy rate and highly irregular menstrual bleeding.

#### **6. Male Pill**
*   **Composition:** Made of *Gossypol*, a derivative of cotton-seed oil.
*   **Mode of Action:** Suppresses spermatogenesis and effectively produces severe oligospermia or azoospermia.
*   **Drawbacks:** It causes permanent azoospermia in up to 10% of men and has systemic toxicity issues. Hence, it is not widely utilized in public health.

---

### Comparison of Government-Supplied OCPs in India

| Feature | MALA-N | MALA-D |
| :--- | :--- | :--- |
| **Type** | Combined OCP | Combined OCP |
| **Estrogen Content** | Ethinyl estradiol (0.03 mg) | Ethinyl estradiol (0.03 mg) |
| **Progestogen Content** | Levonorgestrel (0.15 mg) | Levonorgestrel / Desogestrel (0.15 mg) |
| **Additional Supplement** | 7 brown tablets of Ferrous Fumarate (60 mg) | 7 brown tablets of Ferrous Fumarate (60 mg) |
| **Availability** | Supplied **free of cost** through PHCs and sub-centers | Provided at a **subsidized cost** (Rs. 3/packet) via Social Marketing |

*(Source:)*

---

### **Mnemonic to Remember Oral Contraceptive Types**

> **"<u>C</u>hacha <u>P</u>refers <u>P</u>roviding <u>O</u>ur <u>M</u>en <u>C</u>ontraceptives"**

*   **C** = **C**ombined Oral Pills
*   **P** = **P**rogestogen-Only Pill (Minipill)
*   **P** = **P**ost-coital (Emergency) Pill
*   **O** = **O**nce-a-month Pill
*   **M** = **M**ale Pill (Gossypol)
*   **C** = **C**entchroman (Saheli/Chhaya)

---

### **Clinical Relevance & Patient Management**

*   **Rule for Missed Combined Pills:** If a woman misses a pill for one day, she should take it as soon as she remembers and take the next pill at the usual time (even if it means taking 2 pills on the same day). If she misses *two or more consecutive pills*, the contraceptive effect is lost; she should use a backup barrier method (like condoms) for the rest of the cycle and may require emergency contraception if unprotected sex occurred. 
*   **Absolute Contraindications to Combined OCPs:** Include history of breast/genital cancer, active liver disease, history of thromboembolism, cardiac abnormalities, and undiagnosed abnormal uterine bleeding. These must be thoroughly ruled out before prescription.
*   **Benefits Beyond Contraception:** Combined OCPs provide excellent protection against benign breast diseases (fibroadenoma), pelvic inflammatory disease (PID), ovarian cysts, ovarian cancer, and endometrial cancer.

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
