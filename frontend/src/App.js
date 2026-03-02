import Header from "./components/Header";
import Footer from "./components/Footer";
import {BrowserRouter as Router, Route, Routes} from 'react-router-dom';


function App() {
  return (
    <Router>
    <Header />
    <main className="py-3">
      <Routes>
        <Route path='/' element={<h1>Home</h1>} />
        <Route path='/cart' element={<h1>Cart</h1>} />
        <Route path='/user' element={<h1>User</h1>} />
        <Route path='/addproduct' element={<h1>Add Product</h1>} />
        <Route path='/productlist' element={<h1>Product List</h1>} />
      </Routes>
    </main>
    <Footer />
    </Router>
  );
}

export default App;
