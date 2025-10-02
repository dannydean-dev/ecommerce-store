import Alpine from 'alpinejs'
import './input.css'

// Alpine.js components
Alpine.data('cart', () => ({
  isOpen: false,
  items: [],
  total: 0,
  
  init() {
    this.loadCart()
    this.$watch('items', () => {
      this.calculateTotal()
      this.saveCart()
    })
  },
  
  loadCart() {
    const saved = localStorage.getItem('cart')
    if (saved) {
      this.items = JSON.parse(saved)
    }
  },
  
  saveCart() {
    localStorage.setItem('cart', JSON.stringify(this.items))
  },
  
  addItem(product, quantity = 1) {
    const existingItem = this.items.find(item => item.id === product.id)
    
    if (existingItem) {
      existingItem.quantity += quantity
    } else {
      this.items.push({
        id: product.id,
        title: product.title,
        price: product.price,
        image: product.image,
        quantity: quantity
      })
    }
    
    this.showNotification('Product added to cart!')
  },
  
  removeItem(productId) {
    this.items = this.items.filter(item => item.id !== productId)
    this.showNotification('Product removed from cart!')
  },
  
  updateQuantity(productId, quantity) {
    const item = this.items.find(item => item.id === productId)
    if (item) {
      if (quantity <= 0) {
        this.removeItem(productId)
      } else {
        item.quantity = quantity
      }
    }
  },
  
  calculateTotal() {
    this.total = this.items.reduce((sum, item) => sum + (item.price * item.quantity), 0)
  },
  
  clearCart() {
    this.items = []
    this.showNotification('Cart cleared!')
  },
  
  toggleCart() {
    this.isOpen = !this.isOpen
  },
  
  showNotification(message) {
    // Create notification element
    const notification = document.createElement('div')
    notification.className = 'fixed top-4 right-4 bg-green-500 text-white px-4 py-2 rounded-md shadow-lg z-50 fade-in'
    notification.textContent = message
    
    document.body.appendChild(notification)
    
    // Remove after 3 seconds
    setTimeout(() => {
      notification.remove()
    }, 3000)
  }
}))

Alpine.data('search', () => ({
  query: '',
  results: [],
  isOpen: false,
  isLoading: false,
  
  async search() {
    if (this.query.length < 2) {
      this.results = []
      this.isOpen = false
      return
    }
    
    this.isLoading = true
    this.isOpen = true
    
    try {
      const response = await fetch(`/api/search/?q=${encodeURIComponent(this.query)}`)
      const data = await response.json()
      this.results = data.results || []
    } catch (error) {
      console.error('Search error:', error)
      this.results = []
    } finally {
      this.isLoading = false
    }
  },
  
  selectResult(result) {
    window.location.href = result.url
  },
  
  close() {
    this.isOpen = false
    this.query = ''
    this.results = []
  }
}))

Alpine.data('product', () => ({
  quantity: 1,
  selectedImage: null,
  selectedVariant: null,
  
  addToCart() {
    // This will be handled by the cart component
    this.$dispatch('add-to-cart', {
      product: this.$el.dataset,
      quantity: this.quantity
    })
  },
  
  selectImage(imageUrl) {
    this.selectedImage = imageUrl
  },
  
  selectVariant(variant) {
    this.selectedVariant = variant
  },
  
  incrementQuantity() {
    this.quantity++
  },
  
  decrementQuantity() {
    if (this.quantity > 1) {
      this.quantity--
    }
  }
}))

Alpine.data('modal', () => ({
  isOpen: false,
  
  open() {
    this.isOpen = true
    document.body.style.overflow = 'hidden'
  },
  
  close() {
    this.isOpen = false
    document.body.style.overflow = 'auto'
  }
}))

Alpine.data('tabs', () => ({
  activeTab: 0,
  
  setActiveTab(index) {
    this.activeTab = index
  }
}))

Alpine.data('accordion', () => ({
  openItems: [],
  
  toggle(index) {
    if (this.openItems.includes(index)) {
      this.openItems = this.openItems.filter(item => item !== index)
    } else {
      this.openItems.push(index)
    }
  },
  
  isOpen(index) {
    return this.openItems.includes(index)
  }
}))

Alpine.data('rating', () => ({
  rating: 0,
  hoverRating: 0,
  
  setRating(rating) {
    this.rating = rating
  },
  
  setHoverRating(rating) {
    this.hoverRating = rating
  },
  
  clearHover() {
    this.hoverRating = 0
  },
  
  getStarClass(index) {
    const currentRating = this.hoverRating || this.rating
    if (index <= currentRating) {
      return 'text-yellow-400'
    }
    return 'text-gray-300'
  }
}))

// Global Alpine.js directives
Alpine.directive('loading', (el, { expression }, { evaluateLater, effect }) => {
  const getValue = evaluateLater(expression)
  
  effect(() => {
    getValue(value => {
      if (value) {
        el.classList.add('opacity-50', 'pointer-events-none')
        el.innerHTML = '<div class="loading"></div>'
      } else {
        el.classList.remove('opacity-50', 'pointer-events-none')
      }
    })
  })
})

// Start Alpine.js
window.Alpine = Alpine
Alpine.start()
