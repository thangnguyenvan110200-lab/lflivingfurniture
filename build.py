#!/usr/bin/env python3
"""Tạo index.html (tiếng Việt) và en.html (tiếng Anh) từ cùng một nội dung.
Sửa chữ ở file này, mỗi mục là một cặp ("tiếng Việt", "English"), rồi chạy: python3 build.py"""
from pathlib import Path
ROOT = Path(__file__).parent
EMAIL, PHONE, TEL = "sales.lf@vhg.vn", "+84 903 289 908", "+84903289908"

NAV = [("tong-quan", "Tổng quan", "Overview"), ("san-pham", "Sản phẩm", "Products"),
       ("giai-phap", "Giải pháp", "Solutions"), ("quy-trinh", "Quy trình hợp tác", "How we work"),
       ("nang-luc", "Năng lực sản xuất", "Manufacturing"), ("chat-luong", "Quản trị chất lượng", "Quality"),
       ("thi-truong", "Thị trường và logistics", "Markets and logistics"),
       ("dinh-huong", "Định hướng phát triển", "Direction"), ("lien-he", "Liên hệ", "Contact")]

STATS = [("30+", "30+", "Năm nền tảng VHG Group", "Years of VHG Group foundation"),
         ("3", "3", "Cơ sở sản xuất", "Production facilities"),
         ("87.000 m²", "87,000 m²", "Tổng diện tích mạng lưới", "Total network area"),
         ("2", "2", "Quốc gia sản xuất", "Manufacturing countries"),
         ("1.340+", "1,340+", "Lao động sản xuất", "Production workers"),
         ("300+", "300+", "Container mỗi tháng", "Containers per month")]

PRODUCTS = [
 ("kitchen", "Tủ bếp", "Kitchen cabinets",
  "Tủ hoàn chỉnh, hệ thống tủ, cánh tủ, mặt ngăn kéo, thân tủ, khung và các cấu kiện; phát triển theo yêu cầu hoặc nhãn riêng.",
  "Complete cabinets, cabinet systems, doors, drawer fronts, boxes, frames and components, built to order or under private label."),
 ("vanity", "Tủ lavabo", "Bathroom vanities",
  "Bộ sưu tập tủ độc lập, tủ đôi, sản phẩm tháo lắp; tùy chỉnh kích thước, vật liệu, hoàn thiện và đóng gói.",
  "Freestanding, double and ready-to-assemble collections with custom sizes, materials, finishes and packaging."),
 ("storage", "Nội thất lưu trữ và đồ gia dụng", "Storage and home furniture",
  "Tủ lưu trữ, tủ thấp, các sản phẩm nội thất điểm nhấn và danh mục bán lẻ.",
  "Storage cabinets, low cabinets, accent furniture and retail ranges."),
 ("bedroom", "Nội thất phòng ngủ và phòng khách", "Bedroom and living room",
  "Phát triển bộ sưu tập và sản phẩm theo quy cách, phối hợp vật liệu, phụ kiện và nguồn cung.",
  "Collections and products developed to specification, with coordinated materials, hardware and sourcing."),
 ("panel", "Nguyên vật liệu và cấu kiện", "Materials and components",
  "Cung ứng ván ép, MDF, ván dăm và cấu kiện thân tủ theo quy cách kỹ thuật, kể cả đơn hàng số lượng lớn.",
  "Plywood, MDF, particleboard and cabinet box components to technical specification, including volume orders."),
 ("project", "Giải pháp dự án", "Project supply",
  "Nội thất và nguyên vật liệu đồng bộ cho dự án nhà ở, lưu trú và công trình: hệ tủ, thân tủ, phào chỉ, gom hàng và kế hoạch giao hàng.",
  "Coordinated furniture and materials for residential, hospitality and construction projects: cabinetry, boxes, mouldings, consolidation and delivery planning.")]

VALUES = [
 ("Lấy khách hàng làm trọng tâm", "Customer focus", "Thấu hiểu nhu cầu và phối hợp giải pháp phù hợp với mục tiêu thương mại của từng đối tác.", "We understand each partner's needs and shape solutions around their commercial goals."),
 ("Tốc độ", "Speed", "Chủ động phản hồi và phối hợp triển khai công việc kịp thời.", "We respond early and move work forward on time."),
 ("Chính trực", "Integrity", "Xây dựng niềm tin thông qua sự minh bạch trong quá trình hợp tác.", "We build trust by being transparent throughout the partnership."),
 ("Trách nhiệm", "Accountability", "Đề cao trách nhiệm về chất lượng, tiến độ và việc thực hiện các yêu cầu đã thống nhất.", "We answer for quality, schedule and the requirements we agree to."),
 ("Hợp tác", "Collaboration", "Kết nối khách hàng, nhà máy, nhà cung ứng và các đối tác triển khai.", "We connect customers, factories, suppliers and delivery partners."),
 ("Đổi mới", "Innovation", "Không ngừng cải tiến sản phẩm, quy trình và phương án cung ứng.", "We keep improving products, processes and supply options.")]

PHILO = [
 ("Nhanh", "Fast", "Phản hồi nhanh từ tiếp nhận yêu cầu, báo giá, phát triển mẫu đến triển khai đơn hàng; chủ động xử lý những thay đổi trong quá trình sản xuất.", "Quick responses from enquiry and quotation to sampling and order execution, with changes handled as production runs."),
 ("Tinh gọn", "Lean", "Kết nối mạng lưới sản xuất và chuỗi cung ứng, giảm các khâu trung gian không cần thiết; tối ưu thời gian, nguồn lực và tiến độ.", "A connected production network and supply chain, with fewer unnecessary intermediaries and better use of time and resources."),
 ("Tối ưu chi phí", "Low cost", "Cân đối vật liệu, phương án sản xuất, đóng gói và vận chuyển nhằm tối ưu tổng chi phí, đồng thời duy trì chất lượng theo yêu cầu.", "Materials, production, packaging and freight balanced to optimise total cost while holding the required quality.")]

SOLUTIONS = [
 ("manufacturing", "Sản xuất và quản trị chất lượng", "Manufacturing and quality management",
  "Phối hợp năng lực nhà máy chuyên tủ bếp, tủ lavabo và nội thất trong nhà; điều phối công suất cho chương trình bán lẻ và dự án; kiểm soát chất lượng từ nguyên vật liệu đến thành phẩm, theo yêu cầu của thị trường và khách hàng.",
  "We coordinate factories specialised in kitchen cabinets, vanities and indoor furniture, allocate capacity for retail and project programmes, and control quality from raw material to finished goods to market and customer requirements."),
 ("oem", "OEM/ODM và phát triển sản phẩm theo yêu cầu", "OEM/ODM and custom development",
  "Hỗ trợ thiết kế, kỹ thuật, tùy chỉnh kích thước, vật liệu, bề mặt hoàn thiện và đóng gói. LF phối hợp đánh giá tính khả thi, báo giá, phát triển mẫu và xác nhận mẫu chuẩn trước khi sản xuất.",
  "Support with design, engineering, and custom sizes, materials, finishes and packaging. LF coordinates feasibility review, quotation, sampling and approval of the master sample before production."),
 ("project", "Cung ứng dự án và nguyên vật liệu", "Project and material supply",
  "Cung ứng hệ thống tủ bếp, tủ lavabo và các cấu kiện cho dự án nhà ở, lưu trú và công trình. Mạng lưới nguồn cung hỗ trợ ván ép, MDF, ván dăm, cấu kiện thân tủ và các yêu cầu nguyên vật liệu theo quy cách.",
  "Kitchen cabinet systems, vanities and components for residential, hospitality and construction projects. Our sourcing network covers plywood, MDF, particleboard, cabinet box components and materials to specification."),
 ("logistics", "Logistics và xuất khẩu", "Logistics and export",
  "Phối hợp vận chuyển, gom hàng, tối ưu container, chứng từ, nhãn hàng, thủ tục xuất khẩu và giao hàng quốc tế. Phương án FOB, CIF, DDP và DAP được trao đổi theo điều kiện thương mại đã thống nhất.",
  "Freight, consolidation, container optimisation, documents, labelling, export procedures and international delivery. FOB, CIF, DDP and DAP options are discussed under the agreed commercial terms.")]

STEPS = [
 ("Tiếp nhận và đánh giá khả thi", "Enquiry and feasibility", "Xác nhận bản vẽ, quy cách, số lượng, giá mục tiêu và yêu cầu thị trường.", "Confirm drawings, specifications, quantities, target price and market requirements."),
 ("Tìm nguồn cung và báo giá", "Sourcing and quotation", "Đánh giá nhà máy, nguyên vật liệu, phương án sản xuất và điều khoản thương mại.", "Assess factories, materials, production options and commercial terms."),
 ("Kỹ thuật và phát triển mẫu", "Engineering and sampling", "Lập định mức nguyên vật liệu (BOM), phát triển mẫu, màu hoàn thiện, bao bì và thống nhất mẫu chuẩn.", "Prepare the bill of materials, develop samples, finishes and packaging, and agree the master sample."),
 ("Đơn hàng và kế hoạch sản xuất", "Order and production plan", "Xác nhận đơn đặt hàng, phân bổ công suất, thời gian và điều kiện sẵn sàng sản xuất.", "Confirm the purchase order, allocate capacity and timing, and check production readiness."),
 ("Quản trị chất lượng và sản xuất", "Production and quality", "Theo dõi sản xuất, kiểm tra chất lượng, phối hợp xử lý sai lệch và hành động khắc phục.", "Monitor production, inspect quality, resolve deviations and take corrective action."),
 ("Xuất khẩu và giao hàng", "Export and delivery", "Xác nhận đóng gói, chứng từ, kế hoạch đóng container, vận chuyển và phối hợp hỗ trợ sau giao hàng.", "Confirm packing, documents, container loading and freight, and coordinate after-delivery support.")]

WHY = [
 ("Sản xuất đa quốc gia", "Multi-country production", "Ba cơ sở tại Việt Nam và Campuchia mang đến lựa chọn về công suất, sản phẩm và nguyên vật liệu.", "Three facilities in Vietnam and Cambodia give you options on capacity, products and materials."),
 ("Một đầu mối tích hợp", "One point of contact", "Kết nối yêu cầu, phát triển sản phẩm, sản xuất, kiểm tra và giao hàng qua một đầu mối.", "Requirements, development, production, inspection and delivery run through one contact."),
 ("Phát triển theo yêu cầu", "Built to your brief", "Phối hợp kỹ thuật, mẫu thử, hoàn thiện và đóng gói cho chương trình OEM/ODM.", "Engineering, samples, finishes and packaging coordinated for OEM/ODM programmes."),
 ("Đa dạng sản phẩm và vật liệu", "Broad range", "Kết hợp nội thất, cấu kiện và nguồn vật liệu ván phù hợp từng chương trình.", "Furniture, components and panel materials combined to suit each programme."),
 ("Tối ưu tổng chi phí", "Optimised total cost", "Cân đối phương án sản xuất, vật liệu, đóng gói, kế hoạch container và chất lượng.", "Production, materials, packaging, container planning and quality considered together."),
 ("Kinh nghiệm cung ứng quốc tế", "International supply experience", "Điều phối chuẩn bị xuất khẩu, chứng từ và logistics theo điều kiện thương mại đã thống nhất.", "Export preparation, documents and logistics coordinated under the agreed terms.")]

FACTORIES = [
 (40, "VHG Home", "Khu công nghiệp Châu Đức, Việt Nam", "Chau Duc Industrial Park, Vietnam",
  "Nhà máy chủ lực, tập trung vào tủ bếp, tủ lavabo và đồ nội thất gia dụng. Quy trình tích hợp từ gia công, sơn hoàn thiện đến lắp ráp và đóng gói.",
  "Our main factory, focused on kitchen cabinets, vanities and home furniture, with machining, finishing, assembly and packing on one site."),
 (33, "VHG Cambodia", "Campuchia", "Cambodia",
  "Sản xuất nội thất và tủ bếp bổ trợ cho mạng lưới đa quốc gia, tăng khả năng lựa chọn phương án sản xuất theo từng chương trình.",
  "Furniture and kitchen cabinet production that complements the network and widens the production options for each programme."),
 (14, "VHG Plywood Cambodia", "Campuchia", "Cambodia",
  "Sản xuất ván ép và cung ứng nguyên vật liệu cho nhà sản xuất nội thất, các chương trình tủ bếp và ứng dụng phù hợp yêu cầu kỹ thuật.",
  "Plywood production and material supply for furniture makers, kitchen cabinet programmes and other suitable applications.")]

HOME = [("50", "Máy CNC", "CNC machines"), ("400+", "Lao động sản xuất", "Production workers"), ("100+", "Container mỗi tháng", "Containers per month")]
EQUIP = [
 ("Gia công chính xác", "Precision machining", ["Hệ thống CNC và năng lực chế biến gỗ phục vụ các cấu kiện nội thất"], ["CNC systems and wood processing for furniture components"]),
 ("Sơn và hoàn thiện", "Painting and finishing", ["2 dây chuyền sơn treo", "4 làn sơn lót và sơn phủ độc lập", "2 dây chuyền phủ UV", "2 dây chuyền sơn pallet", "2 dây chuyền phun sơn"], ["2 hanging paint lines", "4 independent primer and topcoat lanes", "2 UV coating lines", "2 pallet paint lines", "2 spray lines"]),
 ("Lắp ráp và đóng gói", "Assembly and packing", ["Phối hợp hoàn thiện sản phẩm, lắp ráp, kiểm tra và đóng gói theo yêu cầu xuất khẩu"], ["Finishing, assembly, inspection and packing to export requirements"])]

QC = [
 ("Kiểm soát nguyên vật liệu", "Incoming materials", "Kiểm tra quy cách và chất lượng đầu vào.", "Check specification and quality on arrival."),
 ("Kiểm tra trong quá trình", "In-process inspection", "Theo dõi gia công, sơn, tính đồng nhất và lắp ráp.", "Monitor machining, painting, consistency and assembly."),
 ("Kiểm tra thành phẩm", "Final inspection", "Xác nhận kích thước, ngoại quan, công năng và yêu cầu đã thống nhất.", "Verify dimensions, appearance, function and agreed requirements."),
 ("Sẵn sàng xuất khẩu", "Export readiness", "Xác nhận bao bì, nhãn, chứng từ và kế hoạch đóng container.", "Confirm packaging, labels, documents and the loading plan.")]

MARKETS = [
 ("Việt Nam", "Vietnam", "Điều phối kinh doanh, văn phòng, phòng trưng bày, kỹ thuật và sản xuất.", "Sales coordination, offices, showroom, engineering and production."),
 ("Campuchia", "Cambodia", "Mạng lưới sản xuất nội thất, tủ bếp và ván ép.", "Furniture, kitchen cabinet and plywood production."),
 ("Hoa Kỳ", "United States", "Thị trường bán lẻ trọng điểm, hỗ trợ khách hàng tại California.", "Key retail market, with customer support in California."),
 ("Châu Âu", "Europe", "Thị trường xuất khẩu và hợp tác thương mại.", "Export market and trade partnerships."),
 ("Mexico", "Mexico", "Thị trường đang phát triển cơ hội cung ứng ván và nguyên vật liệu.", "Developing market for panel and material supply.")]

PROGRAMS = [
 ("kitchen", "Chương trình tủ bếp", "Kitchen cabinet programme", "Hệ tủ bếp, cánh tủ, mặt ngăn kéo, khung và cấu kiện; phối hợp phát triển kỹ thuật, mẫu, sản xuất và đóng gói xuất khẩu.", "Cabinet systems, doors, drawer fronts, frames and components, with engineering, samples, production and export packing."),
 ("vanity", "Bộ sưu tập tủ lavabo", "Vanity collections", "Tùy chỉnh kích thước, vật liệu và hoàn thiện; cấu hình tủ độc lập, tủ đôi và phương án đóng gói phục vụ thị trường.", "Custom sizes, materials and finishes in freestanding and double configurations, with packaging suited to the market."),
 ("panel", "Cung ứng ván và nguyên vật liệu", "Panel and material supply", "Mạng lưới sản xuất ván ép khu vực, tìm nguồn nguyên vật liệu theo quy cách, điều phối khối lượng và giao hàng quốc tế.", "Regional plywood production, materials sourced to specification, volume coordination and international delivery.")]

SUSTAIN = [
 ("Quy cách và tuân thủ", "Specification and compliance", "Xác định yêu cầu vật liệu, nhãn, bao bì, chứng từ và các điểm kiểm tra theo sản phẩm và thị trường. Hồ sơ kiểm tra và chứng nhận phù hợp được trao đổi theo từng chương trình.", "Material, label, packaging, document and inspection requirements are defined by product and market. Test records and certification are discussed for each programme."),
 ("Truy xuất và khắc phục", "Traceability and correction", "Phối hợp hồ sơ nguyên vật liệu, điểm kiểm soát chất lượng và hành động khắc phục khi phát sinh vấn đề.", "Material records, quality checkpoints and corrective action are coordinated when an issue arises."),
 ("Sử dụng nguồn lực hiệu quả", "Efficient use of resources", "Hướng đến tối ưu sử dụng vật liệu, giảm làm lại, cải thiện đóng gói và phối hợp kế hoạch vận chuyển.", "We aim to use materials well, reduce rework, improve packaging and coordinate freight planning.")]

PARTNERS = [
 ("Nhà bán lẻ, nhà nhập khẩu và thương hiệu", "Retailers, importers and brands", "Phát triển danh mục nội thất, sản xuất OEM/ODM, cấu kiện và chương trình cung ứng.", "Range development, OEM/ODM production, components and supply programmes."),
 ("Nhà sản xuất nội thất và tủ bếp", "Furniture and cabinet makers", "Cung ứng ván, nguyên vật liệu và cấu kiện theo quy cách.", "Panels, materials and components to specification."),
 ("Nhà phát triển dự án", "Project developers", "Phối hợp giải pháp sản phẩm, vật liệu, số lượng và kế hoạch giao hàng.", "Products, materials, quantities and delivery schedules coordinated together.")]

ICON = {
 "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16a2 2 0 0 1 2 2v.4l-10 6.2L2 6.4V6a2 2 0 0 1 2-2zm-2 4.7V18a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8.700l-10 6.200z"/></svg>',
 "up": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 15l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>'}


def page(en):
    t = lambda vi, e: e if en else vi
    p = lambda row, i: row[i + 1] if en else row[i]          # cặp cột vi/en liền nhau
    img = lambda n, alt, w, h, lazy=True: f'<img src="assets/img/{n}.jpg" alt="{alt}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}>'
    each = lambda rows, f: "\n".join(f(i, r) for i, r in enumerate(rows))
    langs = f'''<nav class="lang" aria-label="{t("Ngôn ngữ", "Language")}"><a href="index.html" lang="vi"{"" if en else ' aria-current="true"'}>VN</a><a href="en.html" lang="en"{' aria-current="true"' if en else ""}>EN</a></nav>'''
    lines = lambda x: " ".join(f"<span>{q.strip()}.</span>" for q in x.split(".") if q.strip())   # mỗi câu một dòng
    num = lambda n: f"{n},000 m²" if en else f"{n}.000 m²"
    title = t("VHG Living Furniture | Sản xuất và chuỗi cung ứng nội thất toàn cầu", "VHG Living Furniture | Global furniture manufacturing and supply")
    desc = t("Đối tác sản xuất và chuỗi cung ứng nội thất tại Việt Nam và Campuchia: tủ bếp, tủ lavabo, nội thất gia dụng, ván ép và cung ứng dự án, OEM/ODM.",
             "Furniture manufacturing and supply chain partner in Vietnam and Cambodia: kitchen cabinets, vanities, home furniture, plywood and project supply, OEM/ODM.")
    return f'''<!DOCTYPE html>
<html lang="{t("vi", "en")}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{desc}">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/img/hero.jpg">
<meta name="theme-color" content="#143b39">
<link rel="alternate" hreflang="vi" href="index.html">
<link rel="alternate" hreflang="en" href="en.html">
<link rel="icon" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="css/fonts.css">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip" href="#main">{t("Tới nội dung chính", "Skip to content")}</a>
<header class="top">
  <div class="wrap bar">
    {langs}
    <a class="logo" href="#main"><img src="assets/img/logo-vhg-lf.png" alt="VHG Living Furniture" width="305" height="129"></a>
    <div class="right">
      <a class="quote" href="#lien-he">{t("Yêu cầu báo giá", "Request a quote")}</a>
      <button class="burger" id="burger" aria-expanded="false" aria-controls="menu" aria-label="Menu"><i></i><i></i><i></i></button>
    </div>
  </div>
  <nav class="menu" id="menu" aria-label="{t("Menu chính", "Main menu")}" hidden>
    <ul class="wrap">
{each(NAV, lambda i, n: f'      <li><a href="#{n[0]}">{p(n, 1)}</a></li>')}
    </ul>
  </nav>
</header>

<main id="main">
<section class="hero">
  {img("hero", t("Không gian bếp với hệ tủ và đảo bếp gỗ", "Kitchen with cabinetry and a wood island"), 2400, 1350, False)}
  <div class="panel"><div class="in">
    <h1>{lines(t("Một đối tác. Nhiều năng lực. Giải pháp toàn diện.", "One partner. Many capabilities. A complete solution."))}</h1>
    <p>{t("Đối tác sản xuất và chuỗi cung ứng nội thất toàn cầu, kết nối nhà máy tại Việt Nam và Campuchia với các thị trường quốc tế.", "A global furniture manufacturing and supply chain partner, connecting factories in Vietnam and Cambodia with international markets.")}</p>
    <div class="cta"><a class="btn" href="#lien-he">{t("Yêu cầu báo giá", "Request a quote")}</a><a class="lnk" href="#san-pham">{t("Xem sản phẩm", "View products")}</a></div>
  </div></div>
</section>

<section class="sec" id="tong-quan">
  <div class="wrap overview">
    <div>
      <h2>{t("Tổng quan", "Overview")}</h2>
      <p>{t("Thành lập năm 2020, VHG Living Furniture (LF) là đơn vị phát triển chuỗi cung ứng nội thất của VHG Group, kế thừa nền tảng thương mại quốc tế của Tập đoàn từ năm 1993.", "Founded in 2020, VHG Living Furniture (LF) is the furniture supply chain unit of VHG Group, building on the Group's international trading foundation since 1993.")}</p>
      <p>{t("Chúng tôi kết nối nhà bán lẻ, nhà nhập khẩu, nhà phân phối và thương hiệu quốc tế với mạng lưới sản xuất tại Việt Nam và Campuchia.", "We connect international retailers, importers, distributors and brands with a production network in Vietnam and Cambodia.")}</p>
      <p>{t("Thay vì chỉ cung ứng từng sản phẩm riêng lẻ, LF phối hợp chuyên môn kinh doanh, kỹ thuật, phát triển sản phẩm, tìm nguồn cung, quản lý sản xuất, chất lượng và logistics. Khách hàng tiếp cận nhiều năng lực sản xuất thông qua một đầu mối, phù hợp quy cách, khối lượng và mục tiêu thương mại.", "Rather than supplying single products, LF brings together sales, engineering, product development, sourcing, production management, quality and logistics. Customers reach several production capabilities through one contact, matched to their specification, volume and commercial goals.")}</p>
    </div>
    <div>
      <dl class="stats">
{each(STATS, lambda i, s: f'        <div><dd>{p(s, 0)}</dd><dt>{p(s, 2)}</dt></div>')}
      </dl>
      <p class="note">{t("Chỉ số tổng hợp toàn mạng lưới, bao gồm VHG Home. Số liệu theo hồ sơ doanh nghiệp hiện có.", "Figures cover the whole network, including VHG Home, and follow current company records.")}</p>
    </div>
  </div>
</section>

<section class="sec flush" id="san-pham">
  <div class="wrap">
    <h2 class="mid">{t("Sản phẩm và nguyên vật liệu", "Products and materials")}</h2>
    <ul class="grid3 products">
{each(PRODUCTS, lambda i, r: f'      <li>{img("product-" + r[0], p(r, 1), 1000, 880)}<h3>{p(r, 1)}</h3><p>{p(r, 3)}</p></li>')}
    </ul>
  </div>
</section>

<section class="sec grey">
  <div class="wrap">
    <h2 class="mid">{t("Thế mạnh", "Why choose LF")}</h2>
    <ul class="grid3 plain">
{each(WHY, lambda i, r: f'      <li><h3>{p(r, 0)}</h3><p>{p(r, 2)}</p></li>')}
    </ul>
  </div>
</section>

<section class="sec" id="giai-phap">
  <div class="wrap">
    <h2 class="mid">{t("Bốn nhóm giải pháp kinh doanh", "Four business solutions")}</h2>
    <p class="lead">{t("Từ yêu cầu đầu tiên đến lô hàng hoàn thiện, năng lực kỹ thuật, sản xuất, chất lượng và logistics được phối hợp theo từng chương trình.", "From the first enquiry to the finished shipment, engineering, production, quality and logistics are coordinated for each programme.")}</p>
    <div class="tabs">
      <div class="tablist" role="tablist" aria-label="{t("Giải pháp", "Solutions")}">
{each(SOLUTIONS, lambda i, r: f'        <button role="tab" id="tab{i}" aria-controls="pane{i}" aria-selected="{str(i == 0).lower()}"{"" if i == 0 else " tabindex=-1"}>{p(r, 1)}</button>')}
      </div>
{each(SOLUTIONS, lambda i, r: f'      <div class="pane" role="tabpanel" id="pane{i}" aria-labelledby="tab{i}"{"" if i == 0 else " hidden"}>{img("solution-" + r[0], p(r, 1), 1400, 1000)}<p>{p(r, 3)}</p></div>')}
    </div>
  </div>
</section>

<section class="sec deep" id="quy-trinh">
  <div class="wrap">
    <h2>{t("Sáu bước hợp tác", "Six steps of working together")}</h2>
    <ol class="steps">
{each(STEPS, lambda i, r: f'      <li><h3>{p(r, 0)}</h3><p>{p(r, 2)}</p></li>')}
    </ol>
  </div>
</section>

<section class="sec" id="nang-luc">
  <div class="wrap">
    <h2 class="mid">{lines(t("Ba cơ sở. Một mạng lưới tích hợp.", "Three facilities. One integrated network."))}</h2>
    <p class="lead">{t("Các cơ sở tại Việt Nam và Campuchia bổ trợ nhau về năng lực sản xuất, danh mục sản phẩm và nguồn nguyên vật liệu.", "Our sites in Vietnam and Cambodia complement each other in capacity, product range and material supply.")}</p>
    <ul class="sites">
{each(FACTORIES, lambda i, f: f'      <li><div class="area" style="--w:{f[0] / 40 * 100:.1f}%"><b>{num(f[0])}</b></div><div><h3>{f[1]}</h3><p class="where">{p(f, 2)}</p></div><p>{p(f, 4)}</p></li>')}
    </ul>
    <figure class="wide">{img("factory-cnc", t("Máy CNC gia công gỗ trong xưởng sản xuất", "CNC machine cutting wood in a workshop"), 2000, 1000)}</figure>
    <div class="home">
      <div>
        <h3 class="h">{t("Năng lực nhà máy VHG Home", "VHG Home factory capacity")}</h3>
        <dl class="stats three">
{each(HOME, lambda i, s: f'          <div><dd>{s[0]}</dd><dt>{p(s, 1)}</dt></div>')}
        </dl>
        <p>{t("LF phối hợp đội ngũ kỹ thuật và nhà máy để chuyển hóa yêu cầu sản phẩm thành phương án sản xuất. Từ bản vẽ, cấu kiện, vật liệu và phụ kiện đến mẫu, bề mặt hoàn thiện và đóng gói, từng bước được thống nhất với khách hàng trước khi triển khai.", "LF works with engineers and factories to turn product requirements into a production plan. Drawings, components, materials, hardware, samples, finishes and packaging are each agreed with the customer before the programme starts.")}</p>
      </div>
      <div class="equip">
{each(EQUIP, lambda i, r: f'        <div><h4>{p(r, 0)}</h4><ul>' + "".join(f"<li>{x}</li>" for x in p(r, 2)) + '</ul></div>')}
      </div>
    </div>
  </div>
</section>

<section class="sec grey" id="chat-luong">
  <div class="wrap">
    <h2 class="mid">{lines(t("Chất lượng nhất quán. Cung ứng có trách nhiệm.", "Consistent quality. Responsible supply."))}</h2>
    <ol class="qc">
{each(QC, lambda i, r: f'      <li><h3>{p(r, 0)}</h3><p>{p(r, 2)}</p></li>')}
    </ol>
    <ul class="grid3 plain sustain">
{each(SUSTAIN, lambda i, r: f'      <li><h3>{p(r, 0)}</h3><p>{p(r, 2)}</p></li>')}
    </ul>
  </div>
</section>

<section class="sec" id="thi-truong">
  <div class="wrap market">
    <div>
      <h2>{lines(t("Sản xuất khu vực. Giao hàng quốc tế.", "Made in the region. Delivered worldwide."))}</h2>
      <p>{t("LF kết nối sản xuất với logistics tích hợp: điều phối đơn hàng, lựa chọn phương án vận chuyển, chuẩn bị chứng từ, đóng container và giao hàng quốc tế.", "LF links production with integrated logistics: order coordination, freight options, documents, container loading and international delivery.")}</p>
      <p>{t("Điều kiện giao hàng có thể thỏa thuận theo từng chương trình:", "Delivery terms can be agreed for each programme:")}</p>
      <ul class="terms"><li>FOB</li><li>CIF</li><li>DDP</li><li>DAP</li></ul>
    </div>
    <dl class="places">
{each(MARKETS, lambda i, r: f'      <div><dt>{p(r, 0)}</dt><dd>{p(r, 2)}</dd></div>')}
    </dl>
  </div>
</section>

<section class="sec flush">
  <div class="wrap">
    <h2 class="mid">{t("Chương trình cung ứng tiêu biểu", "Typical supply programmes")}</h2>
    <ul class="grid3 products">
{each(PROGRAMS, lambda i, r: f'      <li>{img("program-" + r[0], p(r, 1), 1000, 700)}<h3>{p(r, 1)}</h3><p>{p(r, 3)}</p></li>')}
    </ul>
  </div>
</section>

<section class="sec grey" id="dinh-huong">
  <div class="wrap">
    <h2 class="mid">{t("Định hướng phát triển", "Our direction")}</h2>
    <p class="lead">{t("Phát huy mạng lưới sản xuất tại Việt Nam và Campuchia, phát triển ngành hàng nội thất chiến lược, mở rộng nguồn nguyên vật liệu và nâng cao năng lực phát triển sản phẩm, quản lý chất lượng và cung ứng quốc tế.", "Build on the production network in Vietnam and Cambodia, grow strategic furniture categories, widen material sourcing, and strengthen product development, quality management and international supply.")}</p>
    <figure class="wide">{img("direction", t("Phòng khách với sofa và bàn trà gỗ", "Living room with a sofa and wood coffee tables"), 2000, 860)}</figure>
    <div class="two">
      <div><h3 class="h">{t("Tầm nhìn", "Vision")}</h3><p>{t("Trở thành đối tác chiến lược đáng tin cậy trong chuỗi cung ứng nội thất toàn cầu, phát huy năng lực sản xuất khu vực Đông Nam Á và kiến tạo quan hệ hợp tác quốc tế dài hạn.", "To be a trusted strategic partner in the global furniture supply chain, drawing on Southeast Asian manufacturing and building long-term international partnerships.")}</p></div>
      <div><h3 class="h">{t("Sứ mệnh", "Mission")}</h3><p>{t("Mang đến giá trị lâu dài cho khách hàng nội thất thông qua phát triển sản phẩm, sản xuất cạnh tranh, quản trị chất lượng và giải pháp cung ứng linh hoạt.", "To bring lasting value to furniture customers through product development, competitive manufacturing, quality management and flexible supply solutions.")}</p></div>
    </div>
    <ul class="philo">
{each(PHILO, lambda i, r: f'      <li><h3>{p(r, 0)}</h3><p>{p(r, 2)}</p></li>')}
    </ul>
    <h3 class="h mid">{t("Sáu giá trị cốt lõi", "Six core values")}</h3>
    <ul class="grid3 plain">
{each(VALUES, lambda i, r: f'      <li><h3>{p(r, 0)}</h3><p>{p(r, 2)}</p></li>')}
    </ul>
  </div>
</section>

<section class="port">{img("banner-port", t("Tàu container tại cảng", "Container ship in port"), 2000, 857)}</section>

<section class="sec" id="lien-he">
  <div class="wrap contact">
    <div>
      <h2>{t("Yêu cầu báo giá", "Request a quote")}</h2>
      <p>{t("Chia sẻ yêu cầu sản phẩm, bản thiết kế, quy cách, dự kiến số lượng, thị trường mục tiêu và thời gian giao hàng để cùng trao đổi về tính khả thi, báo giá và phương án sản xuất.", "Tell us about the product, design, specification, expected quantity, target market and delivery time, and we will discuss feasibility, pricing and production options.")}</p>
      <p class="direct"><a href="mailto:{EMAIL}">{ICON["mail"]}{EMAIL}</a><a href="tel:{TEL}">{ICON["phone"]}{PHONE}</a></p>
      <h3 class="h">{t("Cơ hội hợp tác", "Who we work with")}</h3>
      <dl class="places">
{each(PARTNERS, lambda i, r: f'        <div><dt>{p(r, 0)}</dt><dd>{p(r, 2)}</dd></div>')}
      </dl>
    </div>
    <form id="rfq" data-to="{EMAIL}" data-subject="{t("Yêu cầu báo giá", "Quote request")}">
      <label for="f-name">{t("Họ và tên", "Full name")}<input id="f-name" name="name" autocomplete="name" required></label>
      <label for="f-company">{t("Công ty", "Company")}<input id="f-company" name="company" autocomplete="organization"></label>
      <label for="f-product">{t("Sản phẩm quan tâm", "Product of interest")}<select id="f-product" name="product">{"".join(f"<option>{p(r, 1)}</option>" for r in PRODUCTS)}</select></label>
      <label for="f-qty">{t("Số lượng dự kiến", "Expected quantity")}<input id="f-qty" name="qty"></label>
      <label for="f-market">{t("Thị trường mục tiêu", "Target market")}<input id="f-market" name="market"></label>
      <label for="f-time">{t("Thời gian giao hàng", "Delivery time")}<input id="f-time" name="time"></label>
      <label class="full" for="f-msg">{t("Quy cách và yêu cầu khác", "Specification and other requirements")}<textarea id="f-msg" name="msg" rows="5"></textarea></label>
      <div class="full act"><button class="btn dark" type="submit">{t("Soạn email báo giá", "Compose quote email")}</button><button class="copy" type="button" id="copy">{t("Sao chép nội dung", "Copy the text")}</button></div>
      <p class="full note" id="hint" role="status" data-copied="{t("Đã sao chép. Dán vào email gửi tới", "Copied. Paste it into an email to")} {EMAIL}." data-opened="{t("Nếu ứng dụng email không mở, hãy sao chép nội dung và gửi tới", "If your email app does not open, copy the text and send it to")} {EMAIL}.">{t("Nút này mở ứng dụng email của bạn với nội dung đã điền. Bạn có thể đính kèm bản vẽ trước khi gửi.", "This opens your email app with the details filled in. You can attach drawings before sending.")}</p>
    </form>
  </div>
</section>
</main>

<footer>
  <div class="wrap foot">
    <div>
      <img src="assets/img/logo-vhg-lf.png" alt="VHG Living Furniture" width="305" height="129" loading="lazy">
      <p>{t("Đơn vị phát triển chuỗi cung ứng nội thất của VHG Group.", "The furniture supply chain unit of VHG Group.")}</p>
    </div>
    <div>
      <h2>{t("Liên hệ", "Contact")}</h2>
      <p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>{t("Điện thoại", "Phone")}: <a href="tel:{TEL}">{PHONE}</a><br>Website: <a href="{t("https://www.vhg.vn/vi/living-furniture", "https://www.vhg.vn")}">www.vhg.vn</a></p>
      <p>{t("Mạng lưới: Hà Nội, TP. Hồ Chí Minh, Châu Đức, Campuchia và California", "Network: Hanoi, Ho Chi Minh City, Chau Duc, Cambodia and California")}</p>
    </div>
    <nav aria-label="{t("Liên kết nhanh", "Quick links")}">
      <h2>{t("Liên kết nhanh", "Quick links")}</h2>
      <ul>{"".join(f'<li><a href="#{n[0]}">{p(n, 1)}</a></li>' for n in NAV[:8])}</ul>
    </nav>
    <p class="legal">© 2026 VHG Living Furniture. {t("Hình ảnh trên trang mang tính minh họa.", "Images on this site are illustrative.")}</p>
  </div>
</footer>
<div class="dock"><a href="tel:{TEL}">{ICON["phone"]}{t("Gọi điện", "Call")}</a><a href="mailto:{EMAIL}">{ICON["mail"]}Email</a></div>
<a class="totop" href="#main" aria-label="{t("Lên đầu trang", "Back to top")}">{ICON["up"]}</a>
<script src="js/main.js"></script>
</body>
</html>
'''

for name, en in (("index.html", False), ("en.html", True)):
    (ROOT / name).write_text(page(en), encoding="utf-8")
    print("đã tạo", name)
